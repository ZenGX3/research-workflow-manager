# Research Workflow Manager - Project Structure

## Overview
A Flask-based research paper workflow management system with a clean, monochromatic UI design.

## Directory Structure

```
research-workflow-manager/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── database_schema.sql        # MySQL database schema
├── run.sh                     # Quick start script
├── README_FLASK.md            # Documentation
│
├── static/                    # Static assets
│   ├── css/
│   │   └── style.css         # Main stylesheet (monochromatic design)
│   └── images/               # Image assets (if needed)
│
└── templates/                 # HTML templates
    ├── base.html             # Base template with sidebar
    ├── papers.html           # Papers listing page
    ├── paper_detail.html     # Individual paper view
    ├── submit.html           # Paper submission form
    ├── reviews.html          # Reviews dashboard
    └── admin_assign.html     # Admin reviewer assignment
```

## Key Files

### app.py
Main Flask application containing:
- Database connection configuration
- Boilerplate database functions (to be replaced with real queries)
- Route handlers for all pages
- Form handling logic

### database_schema.sql
Complete MySQL schema with:
- 10 tables for managing papers, authors, reviews, etc.
- Many-to-many relationships (paper_authors, paper_topics)
- Citation graph structure
- Indexes for performance
- Sample data

### static/css/style.css
Comprehensive stylesheet featuring:
- Monochromatic color palette (teal/turquoise gradient)
- Snapping sidebar navigation
- Card-based layouts
- Form styles
- Responsive design
- Table and badge components

## Database Tables

1. **papers** - Main paper records
2. **authors** - Author information
3. **affiliations** - Institution affiliations  
4. **paper_authors** - Many-to-many authorship (junction table)
5. **versions** - Version history for submissions
6. **reviews** - Review assignments and submissions
7. **decisions** - Editorial decision history
8. **citations** - Citation graph (paper-to-paper references)
9. **topics** - Research topic categories
10. **paper_topics** - Many-to-many topic assignments (junction table)

## Pages & Routes

| Route | Template | Description |
|-------|----------|-------------|
| `/papers` | papers.html | List all papers with status |
| `/papers/<id>` | paper_detail.html | Detailed paper view |
| `/submit` | submit.html | Paper submission form |
| `/reviews` | reviews.html | Review management |
| `/admin/assign` | admin_assign.html | Reviewer assignment |

## Design System

### Color Palette
```css
--color-primary-light: #f8ffae;
--color-primary-dark: #43c6ac;
--color-bg-main: #fafffe;
--color-text-primary: #1a3d36;
--color-accent: #43c6ac;
```

### Components
- Snapping sidebar (80px → 240px on hover)
- Card layouts with hover effects
- Status badges (color-coded)
- Review score circles
- Form inputs with focus states
- Data tables with hover rows
- Modal dialogs

## Features Implemented

✅ Responsive sidebar navigation  
✅ Paper listing with filtering  
✅ Detailed paper views  
✅ Multi-author submission forms  
✅ Review submission interface  
✅ Admin reviewer assignment  
✅ Version history tracking  
✅ Citation display  
✅ Topic tagging  
✅ Status workflow  

## Features to Implement

⬜ Actual MySQL queries (replace boilerplate)  
⬜ File upload handling (PDF papers)  
⬜ User authentication  
⬜ Email notifications  
⬜ Search & filtering  
⬜ Export functionality  
⬜ Analytics dashboard  
⬜ API endpoints  

## Environment Variables

Required in `.env`:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=research_workflow
FLASK_ENV=development
SECRET_KEY=your-secret-key
```

## Getting Started

1. Install dependencies: `pip install -r requirements.txt`
2. Configure `.env` with MySQL credentials
3. Initialize database: `mysql -u root -p < database_schema.sql`
4. Run application: `python app.py`
5. Access at: `http://localhost:5000`

## Technology Stack

- **Backend**: Python 3.x + Flask 3.0
- **Database**: MySQL 8.x with mysql-connector-python
- **Frontend**: Pure HTML5/CSS3 (no JavaScript frameworks)
- **Design**: Custom CSS with CSS Grid and Flexbox
- **Icons**: Inline SVG icons

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile responsive

## Notes

⚠️ This Flask + MySQL stack is NOT supported for deployment on the devlo platform  
⚠️ All database functions are currently boilerplate - replace with real MySQL queries  
⚠️ No authentication implemented - add before production use  
⚠️ File uploads need implementation  

## Customization Guide

### Change Colors
Edit CSS variables in `static/css/style.css` (lines 1-20)

### Add Pages
1. Create route in `app.py`
2. Create template in `templates/`
3. Add navigation link in `base.html`

### Modify Database
1. Update schema in `database_schema.sql`
2. Update models/functions in `app.py`
3. Run migration script

## License
MIT License
