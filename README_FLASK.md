# Research Workflow Manager

A Flask-based research paper workflow management system with MySQL database integration.

## Features

- **Paper Management**: Submit, track, and manage research papers
- **Author Management**: Many-to-many author-paper relationships with affiliations
- **Review System**: Assign reviewers, submit reviews with scores and comments
- **Decision Workflow**: Track paper status through submission to final decision
- **Version Control**: Track multiple versions of paper submissions
- **Citation Graph**: Manage paper-to-paper citation relationships
- **Topics/Tags**: Many-to-many topic classification for papers
- **Admin Panel**: Assign reviewers and manage workflow

## Tech Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML/CSS (Pure, no frameworks)
- **Design**: Monochromatic color scheme with gradient accents

## Database Schema

The application uses 10 main tables:
- `papers` - Main paper records
- `authors` - Author information
- `affiliations` - Institution affiliations
- `paper_authors` - Many-to-many authorship relationships
- `versions` - Version history for papers
- `reviews` - Review assignments and submissions
- `decisions` - Editorial decisions
- `citations` - Citation graph (paper-to-paper)
- `topics` - Research topic categories
- `paper_topics` - Many-to-many topic assignments

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Database

Copy `.env.example` to `.env` and update with your MySQL credentials:

```bash
cp .env.example .env
```

Edit `.env`:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=research_workflow
```

### 3. Initialize Database

Run the SQL schema file to create the database and tables:

```bash
mysql -u root -p < database_schema.sql
```

### 4. Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Pages

- `/papers` - View all submitted papers
- `/papers/<id>` - Detailed paper view with reviews and versions
- `/submit` - Submit a new paper
- `/reviews` - Review management dashboard
- `/admin/assign` - Admin panel for assigning reviewers

## Customization

### Database Functions

All database operations are located in `app.py` with placeholder functions. Replace the boilerplate code with actual MySQL queries:

```python
def get_all_papers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM papers")
    papers = cursor.fetchall()
    cursor.close()
    conn.close()
    return papers
```

### Styling

The monochromatic design uses gradient colors:
- Primary Light: `#f8ffae`
- Primary Dark: `#43c6ac`

All styles are in `static/css/style.css`. Modify CSS variables at the top of the file to customize colors.

## API Endpoints (To Be Implemented)

Currently, form submissions use standard Flask form handling. You can add RESTful API endpoints as needed:

```python
@app.route('/api/papers', methods=['GET'])
def api_get_papers():
    papers = get_all_papers()
    return jsonify(papers)
```

## Production Deployment

**Note**: This Flask + MySQL setup is not supported on the current platform. For local deployment or hosting elsewhere:

1. Set `FLASK_ENV=production` in `.env`
2. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```
3. Configure MySQL for production
4. Set up a reverse proxy (Nginx) if needed
5. Enable HTTPS with SSL certificates

## Development Notes

- The current implementation uses boilerplate functions that return mock data
- Replace all `# TODO: Replace with actual MySQL query` comments with real database calls
- Add authentication/authorization as needed
- Implement file upload handling for PDF papers
- Add email notifications for review assignments
- Implement search and filtering functionality

## License

MIT License
