from flask import Flask, render_template, request, redirect, url_for, jsonify, flash, send_file
import mysql.connector
from datetime import datetime
import os
import click
import io

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

# MySQL Database Configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'soham3217'),
    'database': os.environ.get('DB_NAME', 'research_workflow')
}

# Database connection helper
def get_db_connection():
    """Get MySQL database connection"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"Database connection error: {err}")
        return None

# ============= BOILERPLATE DATABASE FUNCTIONS =============

# Papers
def get_all_papers():
    """Get all papers with authors"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT p.paper_id, p.title, p.abstract, p.status, p.submitted_at, 
               GROUP_CONCAT(a.first_name, ' ', a.last_name SEPARATOR ', ') AS authors
        FROM papers p
        LEFT JOIN paper_authors pa ON p.paper_id = pa.paper_id
        LEFT JOIN authors a ON pa.author_id = a.author_id
        GROUP BY p.paper_id
        ORDER BY p.submitted_at DESC
    """
    cursor.execute(query)
    papers = cursor.fetchall()
    cursor.close()
    conn.close()
    return papers

def get_all_topics():
    """Get all topics"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT topic_id, name FROM topics ORDER BY name")
    topics = cursor.fetchall()
    cursor.close()
    conn.close()
    return topics

def get_paper_by_id(paper_id):
    """Get detailed paper information"""
    conn = get_db_connection()
    if not conn:
        return None
    cursor = conn.cursor(dictionary=True)

    # Paper details
    cursor.execute("SELECT * FROM papers WHERE paper_id = %s", (paper_id,))
    paper = cursor.fetchone()
    if not paper:
        return None

    # Authors
    cursor.execute("""
        SELECT a.author_id, a.first_name, a.last_name, i.name as affiliation
        FROM authors a
        JOIN paper_authors pa ON a.author_id = pa.author_id
        LEFT JOIN institutions i ON a.institution_id = i.institution_id
        WHERE pa.paper_id = %s
        ORDER BY pa.author_order
    """, (paper_id,))
    paper['authors'] = cursor.fetchall()

    # Topics
    cursor.execute("""
        SELECT t.name
        FROM topics t
        JOIN paper_topics pt ON t.topic_id = pt.topic_id
        WHERE pt.paper_id = %s
    """, (paper_id,))
    paper['topics'] = [row['name'] for row in cursor.fetchall()]

    # Versions
    cursor.execute("SELECT version_number, submitted_at, notes FROM versions WHERE paper_id = %s ORDER BY version_number DESC", (paper_id,))
    paper['versions'] = cursor.fetchall()

    # Reviews
    cursor.execute("""
        SELECT r.reviewer_name, r.score, r.comments, r.review_date, r.decision
        FROM reviews r
        JOIN versions v ON r.version_id = v.version_id
        WHERE v.paper_id = %s
    """, (paper_id,))
    paper['reviews'] = cursor.fetchall()

    # Citations
    cursor.execute("""
        SELECT p.paper_id, p.title
        FROM citations c
        JOIN papers p ON c.cited_paper_id = p.paper_id
        WHERE c.citing_paper_id = %s
    """, (paper_id,))
    paper['citations'] = cursor.fetchall()

    cursor.close()
    conn.close()
    return paper

def submit_paper(data):
    """Submit a new paper"""
    conn = get_db_connection()
    if not conn:
        return {'success': False, 'message': 'Database connection failed'}
    cursor = conn.cursor()

    try:
        # Insert into papers table
        cursor.execute("INSERT INTO papers (title, abstract) VALUES (%s, %s)", (data['title'], data['abstract']))
        paper_id = cursor.lastrowid

        # Insert into versions table
        pdf_content = data['file'].read()
        cursor.execute("INSERT INTO versions (paper_id, version_number, pdf_content) VALUES (%s, 1, %s)", (paper_id, pdf_content))

        # Insert into paper_authors table
        for author_id in data['authors']:
            cursor.execute("INSERT INTO paper_authors (paper_id, author_id, author_order) VALUES (%s, %s, 1)", (paper_id, author_id))

        # Insert into paper_topics table
        for topic_id in data['topics']:
            cursor.execute("INSERT INTO paper_topics (paper_id, topic_id) VALUES (%s, %s)", (paper_id, topic_id))

        conn.commit()
        return {'success': True, 'paper_id': paper_id}
    except mysql.connector.Error as err:
        conn.rollback()
        return {'success': False, 'message': str(err)}
    finally:
        cursor.close()
        conn.close()

# Authors
def get_all_authors():
    """Get all authors"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT a.author_id, a.first_name, a.last_name, a.email, i.name AS institution_name
        FROM authors a
        LEFT JOIN institutions i ON a.institution_id = i.institution_id
        ORDER BY a.last_name, a.first_name
    """
    cursor.execute(query)
    authors = cursor.fetchall()
    cursor.close()
    conn.close()
    return authors

def get_author_by_id(author_id):
    """Get author by ID"""
    conn = get_db_connection()
    if not conn:
        return None
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM authors WHERE author_id = %s", (author_id,))
    author = cursor.fetchone()
    cursor.close()
    conn.close()
    return author

def add_author(first_name, last_name, email, institution_id):
    """Add a new author"""
    conn = get_db_connection()
    if not conn:
        return {'success': False, 'message': 'Database connection failed'}
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO authors (first_name, last_name, email, institution_id) VALUES (%s, %s, %s, %s)", 
                       (first_name, last_name, email, institution_id))
        conn.commit()
        author_id = cursor.lastrowid
        return {'success': True, 'author_id': author_id}
    except mysql.connector.Error as err:
        conn.rollback()
        return {'success': False, 'message': str(err)}
    finally:
        cursor.close()
        conn.close()
def get_institution_by_name(institution_name):
    """Get institution by name"""
    conn = get_db_connection()
    if not conn:
        return None
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM institutions WHERE name = %s", (institution_name,))
    institution = cursor.fetchone()
    cursor.close()
    conn.close()
    return institution

def add_institution(institution_name):
    """Add a new institution"""
    conn = get_db_connection()
    if not conn:
        return None
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO institutions (name) VALUES (%s)", (institution_name,))
        institution_id = cursor.lastrowid
        conn.commit()
        return institution_id
    except mysql.connector.Error as err:
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()

def get_all_institutions():
    """Get all institutions"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT institution_id, name FROM institutions ORDER BY name")
    institutions = cursor.fetchall()
    cursor.close()
    conn.close()
    return institutions

@app.route('/authors/delete/<int:author_id>', methods=['POST'])
def delete_author(author_id):
    """Delete an author"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database connection failed'})
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM authors WHERE author_id = %s", (author_id,))
        conn.commit()
        return jsonify({'success': True, 'message': 'Author deleted successfully!'})
    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({'success': False, 'message': str(err)})
    finally:
        cursor.close()
        conn.close()

@app.route('/authors/edit/<int:author_id>', methods=['GET'])
def edit_author(author_id):
    """Edit an author"""
    author = get_author_by_id(author_id)
    if not author:
        flash('Author not found', 'error')
        return redirect(url_for('authors'))
    institutions = get_all_institutions()
    return render_template('edit_author.html', author=author, institutions=institutions)

@app.route('/authors/update/<int:author_id>', methods=['POST'])
def update_author(author_id):
    """Update an author"""
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    institution_id = request.form.get('institution')

    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database connection failed'})

    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE authors SET first_name = %s, last_name = %s, email = %s, institution_id = %s WHERE author_id = %s",
                       (first_name, last_name, email, institution_id, author_id))
        conn.commit()
        return jsonify({'success': True, 'message': 'Author updated successfully!'})
    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({'success': False, 'message': str(err)})
    finally:
        cursor.close()
        conn.close()

@app.route('/add_author', methods=['GET'])
def add_author_page():
    """Render the add author page"""
    institutions = get_all_institutions()
    return render_template('add_author.html', institutions=institutions)

@app.route('/create_author', methods=['POST'])
def create_author():
    """Create a new author"""
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    institution_name = request.form.get('institution')

    institution_id = None
    if institution_name:
        institution = get_institution_by_name(institution_name)
        if institution:
            institution_id = institution['institution_id']
        else:
            institution_id = add_institution(institution_name)

    result = add_author(first_name, last_name, email, institution_id)
    return jsonify(result)

# Reviews
def get_all_reviews():
    """Get all reviews"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT r.review_id, v.paper_id, p.title AS paper_title, r.reviewer_name, r.score, r.comments, r.decision AS status, r.review_date AS completed_date
        FROM reviews r
        JOIN versions v ON r.version_id = v.version_id
        JOIN papers p ON v.paper_id = p.paper_id
        ORDER BY r.review_date DESC
    """
    cursor.execute(query)
    reviews = cursor.fetchall()
    cursor.close()
    conn.close()
    return reviews

def get_reviews_by_paper(paper_id):
    """Get reviews for a specific paper"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT r.review_id, v.paper_id, p.title AS paper_title, r.reviewer_name, r.score, r.comments, r.decision AS status, r.review_date AS completed_date
        FROM reviews r
        JOIN versions v ON r.version_id = v.version_id
        JOIN papers p ON v.paper_id = p.paper_id
        WHERE v.paper_id = %s
        ORDER BY r.review_date DESC
    """
    cursor.execute(query, (paper_id,))
    reviews = cursor.fetchall()
    cursor.close()
    conn.close()
    return reviews

def submit_review(review_id, score, comments, decision):
    """Submit a review"""
    conn = get_db_connection()
    if not conn:
        return {'success': False, 'message': 'Database connection failed'}
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE reviews SET score = %s, comments = %s, decision = %s, review_date = NOW() WHERE review_id = %s", 
                       (score, comments, decision, review_id))
        conn.commit()
        return {'success': True}
    except mysql.connector.Error as err:
        conn.rollback()
        return {'success': False, 'message': str(err)}
    finally:
        cursor.close()
        conn.close()

# Admin functions
def get_pending_assignments():
    """Get papers that need reviewer assignments"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT p.paper_id, p.title, p.submitted_at, COUNT(r.review_id) AS assigned_reviewers, 3 AS required_reviewers
        FROM papers p
        LEFT JOIN versions v ON p.paper_id = v.paper_id
        LEFT JOIN reviews r ON v.version_id = r.version_id
        WHERE p.status = 'under_review'
        GROUP BY p.paper_id, p.title, p.submitted_at
        HAVING assigned_reviewers < 3
    """
    cursor.execute(query)
    pending = cursor.fetchall()
    cursor.close()
    conn.close()
    return pending

def assign_reviewer(paper_id, reviewer_name, reviewer_email):
    """Assign a reviewer to a paper"""
    conn = get_db_connection()
    if not conn:
        return {'success': False, 'message': 'Database connection failed'}
    cursor = conn.cursor()
    try:
        # Get the latest version_id for the paper
        cursor.execute("SELECT version_id FROM versions WHERE paper_id = %s ORDER BY version_number DESC LIMIT 1", (paper_id,))
        result = cursor.fetchone()
        if not result:
            return {'success': False, 'message': 'No versions found for this paper'}
        version_id = result[0]

        # Call the stored procedure
        cursor.callproc('assign_review', (version_id, reviewer_name, reviewer_email))
        conn.commit()
        return {'success': True}
    except mysql.connector.Error as err:
        conn.rollback()
        return {'success': False, 'message': str(err)}
    finally:
        cursor.close()
        conn.close()

def get_available_reviewers():
    """Get list of available reviewers"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT a.author_id, a.first_name, a.last_name, GROUP_CONCAT(t.name SEPARATOR ', ') AS expertise
        FROM authors a
        LEFT JOIN paper_authors pa ON a.author_id = pa.author_id
        LEFT JOIN paper_topics pt ON pa.paper_id = pt.paper_id
        LEFT JOIN topics t ON pt.topic_id = t.topic_id
        GROUP BY a.author_id, a.first_name, a.last_name
    """
    cursor.execute(query)
    reviewers = cursor.fetchall()
    cursor.close()
    conn.close()
    return reviewers

# Decisions
def get_paper_decisions(paper_id):
    """Get decision history for a paper"""
    conn = get_db_connection()
    if not conn:
        return []
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT r.decision, r.review_date AS date, r.reviewer_name AS editor
        FROM reviews r
        JOIN versions v ON r.version_id = v.version_id
        WHERE v.paper_id = %s
        ORDER BY r.review_date DESC
    """
    cursor.execute(query, (paper_id,))
    decisions = cursor.fetchall()
    cursor.close()
    conn.close()
    return decisions

def make_decision(paper_id, decision):
    """Make a decision on a paper"""
    conn = get_db_connection()
    if not conn:
        return {'success': False, 'message': 'Database connection failed'}
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE papers SET status = %s WHERE paper_id = %s", (decision, paper_id))
        conn.commit()
        return {'success': True}
    except mysql.connector.Error as err:
        conn.rollback()
        return {'success': False, 'message': str(err)}
    finally:
        cursor.close()
        conn.close()


# ============= ROUTES =============

@app.route('/')
def index():
    """Redirect to papers page"""
    return redirect(url_for('papers'))

@app.route('/authors')
def authors():
    """List all authors"""
    authors_list = get_all_authors()
    return render_template('authors.html', authors=authors_list)

@app.route('/papers')
def papers():
    """List all papers"""
    papers_list = get_all_papers()
    return render_template('papers.html', papers=papers_list)

@app.route('/papers/<int:paper_id>')
def paper_detail(paper_id):
    """View detailed paper information"""
    paper = get_paper_by_id(paper_id)
    return render_template('paper_detail.html', paper=paper)

@app.route('/papers/<int:paper_id>/download')
def download_paper(paper_id):
    """Download a paper's PDF"""
    conn = get_db_connection()
    if not conn:
        return "Database connection failed", 500
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.title, v.pdf_content
        FROM versions v
        JOIN papers p ON v.paper_id = p.paper_id
        WHERE v.paper_id = %s
        ORDER BY v.version_number DESC
        LIMIT 1
    """, (paper_id,))
    version = cursor.fetchone()
    cursor.close()
    conn.close()

    if not version or not version['pdf_content']:
        return "PDF not found", 404

    return send_file(
        io.BytesIO(version['pdf_content']),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f"{version['title']}.pdf"
    )

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    """Submit a new paper"""
    if request.method == 'POST':
        # Get form data
        data = {
            'title': request.form.get('title'),
            'abstract': request.form.get('abstract'),
            'authors': [int(author_id) for author_id in request.form.get('author_ids').split(',') if author_id.strip().isdigit()],
            'topics': request.form.getlist('topic_ids'),
            'file': request.files.get('file')
        }
        result = submit_paper(data)
        return jsonify(result)
    
    topics = get_all_topics()
    return render_template('submit.html', topics=topics)

@app.route('/papers/delete/<int:paper_id>', methods=['POST'])
def delete_paper(paper_id):
    """Delete a paper"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database connection failed'})
    cursor = conn.cursor()
    try:
        # Note: You might want to handle related records in other tables (paper_authors, etc.)
        # This is a simple delete for demonstration.
        cursor.execute("DELETE FROM papers WHERE paper_id = %s", (paper_id,))
        conn.commit()
        return jsonify({'success': True, 'message': 'Paper deleted successfully!'})
    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({'success': False, 'message': str(err)})
    finally:
        cursor.close()
        conn.close()

@app.route('/papers/edit/<int:paper_id>', methods=['GET'])
def edit_paper(paper_id):
    """Edit a paper"""
    paper = get_paper_by_id(paper_id)
    if not paper:
        flash('Paper not found', 'error')
        return redirect(url_for('papers'))
    topics = get_all_topics()
    return render_template('edit_paper.html', paper=paper, topics=topics)

@app.route('/papers/update/<int:paper_id>', methods=['POST'])
def update_paper(paper_id):
    """Update a paper"""
    data = {
        'title': request.form.get('title'),
        'abstract': request.form.get('abstract'),
        'authors': request.form.get('author_ids').split(',') if request.form.get('author_ids') else [],
        'topics': request.form.getlist('topic_ids'),
    }

    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database connection failed'})

    cursor = conn.cursor()
    try:
        # Update paper table
        cursor.execute("UPDATE papers SET title = %s, abstract = %s WHERE paper_id = %s",
                       (data['title'], data['abstract'], paper_id))

        # Update paper_authors
        cursor.execute("DELETE FROM paper_authors WHERE paper_id = %s", (paper_id,))
        for author_id in data['authors']:
            cursor.execute("INSERT INTO paper_authors (paper_id, author_id, author_order) VALUES (%s, %s, 1)", (paper_id, author_id))

        # Update paper_topics
        cursor.execute("DELETE FROM paper_topics WHERE paper_id = %s", (paper_id,))
        for topic_id in data['topics']:
            cursor.execute("INSERT INTO paper_topics (paper_id, topic_id) VALUES (%s, %s)", (paper_id, topic_id))

        conn.commit()
        return jsonify({'success': True, 'message': 'Paper updated successfully!'})
    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({'success': False, 'message': str(err)})
    finally:
        cursor.close()
        conn.close()

@app.route('/reviews')
def reviews():
    """List all reviews"""
    reviews_list = get_all_reviews()
    return render_template('reviews.html', reviews=reviews_list)

@app.route('/reviews/submit', methods=['POST'])
def submit_review_route():
    """Submit a review"""
    review_id = request.form.get('review_id')
    score = request.form.get('score')
    comments = request.form.get('comments')
    decision = request.form.get('recommendation')
    result = submit_review(review_id, score, comments, decision)
    return jsonify(result)

@app.route('/reviews/delete/<int:review_id>', methods=['POST'])
def delete_review(review_id):
    """Delete a review"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'success': False, 'message': 'Database connection failed'})
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM reviews WHERE review_id = %s", (review_id,))
        conn.commit()
        return jsonify({'success': True, 'message': 'Review deleted successfully!'})
    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({'success': False, 'message': str(err)})
    finally:
        cursor.close()
        conn.close()

@app.route('/reviews/edit/<int:review_id>', methods=['GET'])
def edit_review(review_id):
    """Edit a review"""
    conn = get_db_connection()
    if not conn:
        flash('Database connection failed', 'error')
        return redirect(url_for('reviews'))
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM reviews WHERE review_id = %s", (review_id,))
    review = cursor.fetchone()
    cursor.close()
    conn.close()
    if not review:
        flash('Review not found', 'error')
        return redirect(url_for('reviews'))
    return render_template('edit_review.html', review=review)

@app.route('/reviews/update/<int:review_id>', methods=['POST'])
def update_review(review_id):
    """Update a review"""
    score = request.form.get('score')
    comments = request.form.get('comments')
    decision = request.form.get('recommendation')
    result = submit_review(review_id, score, comments, decision)
    return jsonify(result)

@app.route('/admin/assign', methods=['GET', 'POST'])
def admin_assign():
    """Admin page for assigning reviewers"""
    if request.method == 'POST':
        paper_id = request.form.get('paper_id')
        reviewer_id = request.form.get('reviewer_id')
        
        reviewer = get_author_by_id(reviewer_id)
        if not reviewer:
            return jsonify({'success': False, 'message': 'Reviewer not found'})
        
        result = assign_reviewer(paper_id, reviewer['first_name'] + ' ' + reviewer['last_name'], reviewer['email'])
        return jsonify(result)
    
    pending = get_pending_assignments()
    reviewers = get_available_reviewers()
    return render_template('admin_assign.html', pending=pending, reviewers=reviewers)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)