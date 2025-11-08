# Research Workflow Manager

A Flask-based web application to manage the submission, review, and publication workflow of research papers. This project provides a complete system for authors, reviewers, and editors to interact with the academic publishing process.

## Features

*   **Paper Submission:** Authors can submit new research papers, including title, abstract, and a PDF file.
*   **Author Management:** Add, edit, and delete authors and their institutional affiliations.
*   **Review Management:** Assign reviewers to papers, and allow reviewers to submit their feedback with a score, comments, and a recommendation.
*   **Versioning:** Tracks different versions of a submitted paper.
*   **Decision Making:** Editors can make decisions on papers (e.g., accept, reject, needs revision).
*   **Citation Tracking:** A system to manage citations between papers.
*   **Topic Tagging:** Papers can be tagged with relevant research topics.
*   **Monochromatic UI:** A clean and modern user interface built with pure CSS.

## Tech Stack

*   **Backend:** Python with Flask
*   **Database:** MySQL
*   **Frontend:** HTML5, CSS3
*   **Dependencies:**
    *   `Flask`
    *   `mysql-connector-python`
    *   `python-dotenv`
    *   `Werkzeug`
    *   `PyPDF2`

## Database Schema

The database consists of 10 tables to manage the entire workflow:

*   `papers`: Core table for research papers.
*   `authors`: Information about the authors.
*   `institutions`: Affiliations of the authors.
*   `paper_authors`: Many-to-many relationship between papers and authors.
*   `versions`: Stores different versions of a paper.
*   `reviews`: Contains the reviews for each paper.
*   `decisions`: Records the editorial decisions.
*   `citations`: Manages citations between papers.
*   `topics`: A list of research topics.
*   `paper_topics`: Many-to-many relationship between papers and topics.

For a detailed schema, please refer to the `DATABASE_DIAGRAM.txt` file.

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

*   Python 3.8+
*   MySQL 8.0+

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/research-workflow-manager.git
    cd research-workflow-manager
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up the database:**
    *   Make sure your MySQL server is running.
    *   Create the database and tables using the provided SQL script:
        ```bash
        mysql -u your_username -p < project_func_triggers_proc.sql
        ```

5.  **Configure environment variables:**
    *   Create a `.env` file by copying the example file:
        ```bash
        cp .env.example .env
        ```
    *   Edit the `.env` file with your database credentials:
        ```
        DB_HOST=localhost
        DB_USER=your_mysql_username
        DB_PASSWORD=your_mysql_password
        DB_NAME=research_workflow
        ```

### Usage

Run the Flask application with the following command:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`.

## Project Structure

```
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── project_func_triggers_proc.sql # MySQL database schema and stored procedures
├── run.sh                      # Quick start script
├── static/                     # Static assets (CSS, images)
└── templates/                  # HTML templates
```

## Contributing

Contributions are welcome! Please feel free to submit a pull request.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
