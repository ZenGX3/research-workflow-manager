DROP TABLE IF EXISTS citations;
DROP TABLE IF EXISTS paper_topics;
DROP TABLE IF EXISTS topics;
DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS paper_authors;
DROP TABLE IF EXISTS versions;
DROP TABLE IF EXISTS papers;
DROP TABLE IF EXISTS authors;
DROP TABLE IF EXISTS institutions;

CREATE TABLE institutions (
    institution_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL UNIQUE,
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE authors (
    author_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE,
    institution_id INT,
    FOREIGN KEY (institution_id) REFERENCES institutions(institution_id)
        ON DELETE SET NULL
);

CREATE TABLE papers (
    paper_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(500) NOT NULL,
    abstract TEXT,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('submitted', 'under_review', 'accepted', 'rejected') DEFAULT 'submitted'
);

CREATE TABLE versions (
    version_id INT AUTO_INCREMENT PRIMARY KEY,
    paper_id INT NOT NULL,
    version_number INT NOT NULL,
    pdf_content LONGBLOB NOT NULL,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    FOREIGN KEY (paper_id) REFERENCES papers(paper_id) ON DELETE CASCADE,
    UNIQUE(paper_id, version_number)
);

CREATE TABLE paper_authors (
    paper_id INT NOT NULL,
    author_id INT NOT NULL,
    author_order INT NOT NULL,
    PRIMARY KEY(paper_id, author_id),
    FOREIGN KEY (paper_id) REFERENCES papers(paper_id) ON DELETE CASCADE,
    FOREIGN KEY (author_id) REFERENCES authors(author_id) ON DELETE CASCADE
);

CREATE TABLE reviews (
    review_id INT AUTO_INCREMENT PRIMARY KEY,
    version_id INT NOT NULL,
    reviewer_name VARCHAR(255) NOT NULL,
    reviewer_email VARCHAR(255),
    review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    score INT CHECK (score >= 1 AND score <= 10),
    comments TEXT,
    decision ENUM('pending', 'accept', 'reject', 'minor-revisions', 'major-revisions') DEFAULT 'pending',
    FOREIGN KEY (version_id) REFERENCES versions(version_id) ON DELETE CASCADE
);

CREATE TABLE topics (
    topic_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE paper_topics (
    paper_id INT NOT NULL,
    topic_id INT NOT NULL,
    PRIMARY KEY(paper_id, topic_id),
    FOREIGN KEY (paper_id) REFERENCES papers(paper_id) ON DELETE CASCADE,
    FOREIGN KEY (topic_id) REFERENCES topics(topic_id) ON DELETE CASCADE
);

CREATE TABLE citations (
    citing_paper_id INT NOT NULL,
    cited_paper_id INT NOT NULL,
    PRIMARY KEY (citing_paper_id, cited_paper_id),
    FOREIGN KEY (citing_paper_id) REFERENCES papers(paper_id) ON DELETE CASCADE,
    FOREIGN KEY (cited_paper_id) REFERENCES papers(paper_id) ON DELETE CASCADE,
    CONSTRAINT no_self_citation CHECK (citing_paper_id <> cited_paper_id)
);