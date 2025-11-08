# Quick Start Guide - Research Workflow Manager

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.8+ installed
- MySQL 8.0+ installed and running
- pip package manager

### Step 1: Install MySQL (if not installed)

**macOS:**
```bash
brew install mysql
brew services start mysql
```

**Ubuntu/Debian:**
```bash
sudo apt-get install mysql-server
sudo systemctl start mysql
```

**Windows:**
Download from https://dev.mysql.com/downloads/mysql/

### Step 2: Configure Database

1. **Create Database:**
```bash
mysql -u root -p < database_schema.sql
```

2. **Configure Environment:**
```bash
cp .env.example .env
```

Edit `.env` with your MySQL credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=research_workflow
```

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or use virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

Application will be available at: **http://localhost:5000**

## 📋 What You Get

### Pages Created:
1. **Papers List** (`/papers`) - Browse all submitted papers
2. **Paper Details** (`/papers/:id`) - View individual paper with reviews
3. **Submit Paper** (`/submit`) - Submission form with multi-author support
4. **Reviews** (`/reviews`) - Review management dashboard
5. **Admin Panel** (`/admin/assign`) - Assign reviewers to papers

### Database Tables:
- ✅ papers
- ✅ authors
- ✅ affiliations
- ✅ paper_authors (many-to-many)
- ✅ versions
- ✅ reviews
- ✅ decisions
- ✅ citations
- ✅ topics
- ✅ paper_topics (many-to-many)

### Design Features:
- ✅ Snapping sidebar navigation (80px → 240px on hover)
- ✅ Monochromatic color scheme with gradient accents
- ✅ Light background (#fafffe) with teal gradient (#f8ffae, #43c6ac)
- ✅ Minimalist icons
- ✅ Responsive design
- ✅ Card-based layouts
- ✅ Status badges
- ✅ Review scoring system

## 🔧 Next Steps

### 1. Replace Boilerplate Functions

All functions in `app.py` currently return mock data. Replace them with real MySQL queries using examples from `mysql_query_examples.py`.

**Example:**
```python
# Replace this:
def get_all_papers():
    return [...]  # Mock data

# With this:
def get_all_papers():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM papers")
    papers = cursor.fetchall()
    cursor.close()
    conn.close()
    return papers
```

### 2. Implement File Uploads

Add file upload handling for PDF papers:
```python
import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'uploads/papers'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/submit', methods=['POST'])
def submit():
    file = request.files['file']
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
```

### 3. Add Authentication

Consider using Flask-Login for user authentication:
```bash
pip install flask-login
```

### 4. Add Search Functionality

Implement search using examples in `mysql_query_examples.py`:
```python
@app.route('/search')
def search():
    query = request.args.get('q', '')
    papers = search_papers(query)
    return render_template('papers.html', papers=papers)
```

## 📁 File Structure

```
research-workflow-manager/
├── app.py                      # Main application
├── database_schema.sql         # Database schema
├── requirements.txt            # Dependencies
├── .env                        # Configuration (create from .env.example)
│
├── templates/                  # HTML templates
│   ├── base.html              # Base layout with sidebar
│   ├── papers.html            # Papers listing
│   ├── paper_detail.html      # Paper details
│   ├── submit.html            # Submission form
│   ├── reviews.html           # Reviews dashboard
│   └── admin_assign.html      # Admin panel
│
└── static/                     # Static files
    └── css/
        └── style.css          # Styles
```

## 🎨 Customization

### Change Colors

Edit `static/css/style.css`:
```css
:root {
    --color-primary-light: #f8ffae;  /* Change this */
    --color-primary-dark: #43c6ac;   /* And this */
    --color-accent: #43c6ac;         /* And this */
}
```

### Add New Page

1. Create route in `app.py`:
```python
@app.route('/my-page')
def my_page():
    return render_template('my_page.html')
```

2. Create template in `templates/my_page.html`:
```html
{% extends "base.html" %}
{% block content %}
<!-- Your content -->
{% endblock %}
```

3. Add navigation link in `templates/base.html`

## ⚠️ Important Notes

1. **This is NOT deployable on devlo platform** - Flask + MySQL is a custom stack
2. **All database functions are boilerplate** - Replace with real queries
3. **No authentication implemented** - Add before production
4. **File uploads not implemented** - Add according to your needs

## 🐛 Troubleshooting

### Can't connect to MySQL
```bash
# Check if MySQL is running
mysql --version
mysql -u root -p  # Test connection

# Update .env with correct credentials
```

### Module not found
```bash
pip install -r requirements.txt
```

### Port 5000 already in use
Change port in `app.py`:
```python
app.run(debug=True, port=5001)  # Use different port
```

## 📚 Documentation Files

- `README_FLASK.md` - Full documentation
- `PROJECT_STRUCTURE.md` - Project structure details
- `mysql_query_examples.py` - Example MySQL implementations
- `database_schema.sql` - Database schema with comments

## 🆘 Need Help?

1. Check `mysql_query_examples.py` for query implementations
2. Review `database_schema.sql` for table structures
3. See `PROJECT_STRUCTURE.md` for architecture details
4. Read `README_FLASK.md` for full documentation

## ✅ Checklist

- [ ] MySQL installed and running
- [ ] Database created from schema file
- [ ] `.env` configured with credentials
- [ ] Python dependencies installed
- [ ] Application running on localhost:5000
- [ ] Can access all pages
- [ ] Ready to replace boilerplate functions

---

**Built with Flask + MySQL + Pure HTML/CSS**

Enjoy building your research workflow manager! 🔬📄
