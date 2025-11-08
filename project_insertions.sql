INSERT INTO institutions (name, address) VALUES
('Indian Institute of Science', 'Bangalore, India'),
('Stanford University', 'California, USA'),
('IIT Bombay', 'Mumbai, India'),
('MIT', 'Cambridge, USA'),
('Tsinghua University', 'Beijing, China');

INSERT INTO authors (first_name, last_name, email, institution_id) VALUES
('Ravi', 'Kumar', 'ravi.kumar@iisc.ac.in', 1),
('Sara', 'Lee', 'saralee@stanford.edu', 2),
('Priya', 'Patel', 'priya.patel@iitb.ac.in', 3),
('Tom', 'Smith', 'tom.smith@mit.edu', 4),
('Mei', 'Chen', 'mei.chen@tsinghua.edu.cn', 5);

INSERT INTO topics (name) VALUES
('Artificial Intelligence'),
('Database Systems'),
('Machine Learning'),
('Algorithms'),
('Cybersecurity');

INSERT INTO papers (title, abstract, status) VALUES
('Deep Learning Approaches in AI', 'A review of DL techniques.', 'submitted'),
('Efficient Queries in Modern DBMS', 'Optimizing queries.', 'accepted'),
('Graph Algorithms for Social Networks', 'Analysis of graph algorithms.', 'under_review'),
('Secure Data Storage Solutions', 'Methods of securing databases.', 'submitted'),
('Advancements in Neural Networks', 'Recent developments.', 'rejected');

INSERT INTO versions (paper_id, version_number, pdf_content, notes) VALUES
(1, 1, 'uploads/paper_1.pdf', 'Initial submission.'),
(1, 2, 'uploads/paper_1.pdf', 'Revised after feedback.'),
(2, 1, 'uploads/paper_2.pdf', 'Initial submission.'),
(3, 1, 'uploads/paper_3.pdf', 'First draft.'),
(4, 1, 'uploads/paper_4.pdf', 'Submitted for review.');

INSERT INTO paper_authors (paper_id, author_id, author_order) VALUES
(1, 1, 1),
(1, 2, 2),
(2, 3, 1),
(3, 4, 1),
(4, 5, 1);

INSERT INTO paper_topics (paper_id, topic_id) VALUES
(1, 1),
(1, 3),
(2, 2),
(3, 4),
(4, 5);

INSERT INTO citations (citing_paper_id, cited_paper_id) VALUES
(1, 2),
(2, 3),
(3, 4),
(4, 5),
(2, 1);

INSERT INTO reviews (version_id, reviewer_name, reviewer_email, score, comments, decision) VALUES
(1, 'Arjun Sen', 'arjun.sen@reviewer.org', 8, 'Good work, minor revisions needed.', 'minor-revisions'),
(2, 'Maria Gomez', 'maria.gomez@reviewer.org', 9, 'Well-written and comprehensive.', 'accept'),
(3, 'Lee Wang', 'lee.wang@reviewer.org', 6, 'Some improvements recommended.', 'minor-revisions'),
(4, 'Ahmed Ali', 'ahmed.ali@reviewer.org', 5, 'Needs more references.', 'reject'),
(5, 'Sophia Lee', 'sophia.lee@reviewer.org', 7, 'Interesting ideas.', 'accept');
