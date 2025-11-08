--Triggers
--1. Automatically set paper status to ‘under_review’ when the first review is added:
CREATE TRIGGER trg_first_review_paper_status
AFTER INSERT ON reviews
FOR EACH ROW
BEGIN
    DECLARE numReviews INT;
    SELECT COUNT(*) INTO numReviews FROM reviews
    WHERE version_id IN (SELECT version_id FROM versions WHERE paper_id = 
        (SELECT paper_id FROM versions WHERE version_id = NEW.version_id LIMIT 1));
    IF numReviews = 1 THEN
        UPDATE papers SET status = 'under_review'
        WHERE paper_id = (SELECT paper_id FROM versions WHERE version_id = NEW.version_id LIMIT 1);
    END IF;
END;

--2. Audit log entry after new citation is inserted:
CREATE TABLE citation_audit (
    id INT AUTO_INCREMENT PRIMARY KEY,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    citing_paper INT,
    cited_paper INT,
    note VARCHAR(255)
);

CREATE TRIGGER trg_citation_audit
AFTER INSERT ON citations
FOR EACH ROW
INSERT INTO citation_audit (citing_paper, cited_paper, note)
VALUES (NEW.citing_paper_id, NEW.cited_paper_id, 'Citation Added');


--Procedures
--1. Assign review to a paper version and update reviewer info:
DELIMITER //
CREATE PROCEDURE assign_review(IN version INT, IN rname VARCHAR(255), IN remail VARCHAR(255))
BEGIN
    INSERT INTO reviews (version_id, reviewer_name, reviewer_email, decision)
    VALUES (version, rname, remail, 'pending');
END //
DELIMITER ;

--2. Get papers by topic (using JOIN):
DELIMITER //
CREATE PROCEDURE get_papers_by_topic(IN topicName VARCHAR(255))
BEGIN
    SELECT papers.paper_id, papers.title
    FROM papers 
    JOIN paper_topics ON papers.paper_id = paper_topics.paper_id
    JOIN topics ON paper_topics.topic_id = topics.topic_id
    WHERE topics.name = topicName;
END //
DELIMITER ;


--Functions
--1. Calculates how many versions exist for a given paper.
DELIMITER $$
CREATE FUNCTION count_versions(paperId INT)
RETURNS INT
DETERMINISTIC
BEGIN
    DECLARE total INT;
    SELECT COUNT(*) INTO total FROM versions WHERE paper_id = paperId;
    RETURN total;
END $$
DELIMITER ;

SELECT title, count_versions(paper_id) AS version_count FROM papers;

--2. Returns the highest version number for a paper.
DELIMITER $$
CREATE FUNCTION latest_version(paperId INT)
RETURNS INT
DETERMINISTIC
BEGIN
    DECLARE v INT;
    SELECT MAX(version_number) INTO v FROM versions WHERE paper_id = paperId;
    RETURN IFNULL(v, 0);
END $$
DELIMITER ;

SELECT paper_id, latest_version(paper_id) AS latest_version FROM papers;

--3. Concatenates the first and last name for an author.
DELIMITER $$
CREATE FUNCTION author_full_name(aid INT)
RETURNS VARCHAR(255)
DETERMINISTIC
BEGIN
    DECLARE fname VARCHAR(100);
    DECLARE lname VARCHAR(100);
    DECLARE fullname VARCHAR(255);
    SELECT first_name, last_name INTO

--Queries
--1. Nested query to find authors of papers citing a specific paper:
SELECT DISTINCT a.first_name, a.last_name
FROM authors a
JOIN paper_authors pa ON a.author_id = pa.author_id
JOIN papers p ON pa.paper_id = p.paper_id
WHERE p.paper_id IN (
    SELECT citing_paper_id FROM citations WHERE cited_paper_id = 1
);

--2. Papers with more than 2 topics (Grouping and HAVING clause):
SELECT p.paper_id, p.title, COUNT(pt.topic_id) AS topic_count
FROM papers p
JOIN paper_topics pt ON p.paper_id = pt.paper_id
GROUP BY p.paper_id, p.title
HAVING topic_count > 2;

--3. Latest version and decision for each paper:
SELECT p.paper_id, p.title, v.version_number, r.decision
FROM papers p
JOIN versions v ON p.paper_id = v.paper_id
LEFT JOIN reviews r ON v.version_id = r.version_id
WHERE v.version_number = (
    SELECT MAX(version_number) FROM versions v2 WHERE v2.paper_id = p.paper_id
);

--4. Number of papers per institution (aggregates and JOINs):
SELECT i.name AS institution, COUNT(DISTINCT pa.paper_id) AS paper_count
FROM institutions i
JOIN authors a ON i.institution_id = a.institution_id
JOIN paper_authors pa ON a.author_id = pa.author_id
GROUP BY i.name;
