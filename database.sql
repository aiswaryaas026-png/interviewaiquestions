CREATE DATABASE IF NOT EXISTS interview_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE interview_ai;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('student','admin') NOT NULL DEFAULT 'student',
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE interview_sessions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  job_role VARCHAR(100) NOT NULL,
  difficulty ENUM('easy','medium','hard') DEFAULT 'medium',
  mode ENUM('text','voice') DEFAULT 'text',
  overall_score FLOAT,
  started_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  completed_at DATETIME,
  CONSTRAINT fk_sess_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_sess_user (user_id)
);

CREATE TABLE questions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  category VARCHAR(50) NOT NULL,
  job_role VARCHAR(100),
  difficulty ENUM('easy','medium','hard') DEFAULT 'medium',
  text TEXT NOT NULL,
  INDEX idx_q_category (category)
);

CREATE TABLE answers (
  id INT AUTO_INCREMENT PRIMARY KEY,
  session_id INT NOT NULL,
  question_text TEXT NOT NULL,
  answer_text TEXT,
  score FLOAT,
  feedback TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_ans_sess FOREIGN KEY (session_id) REFERENCES interview_sessions(id) ON DELETE CASCADE,
  INDEX idx_ans_sess (session_id)
);

CREATE TABLE resumes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  filename VARCHAR(255) NOT NULL,
  extracted_text LONGTEXT,
  ats_score FLOAT,
  analysis TEXT,
  uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_res_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_res_user (user_id)
);

CREATE TABLE chat_messages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  sender ENUM('user','ai') NOT NULL,
  message TEXT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_chat_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_chat_user (user_id)
);

INSERT INTO questions (category, job_role, difficulty, text) VALUES
('HR', 'General', 'easy', 'Tell me about yourself.'),
('HR', 'General', 'medium', 'Describe a time you handled a conflict in a team.'),
('Technical', 'Python Developer', 'medium', 'Explain the difference between a list and a tuple in Python.'),
('Technical', 'Python Developer', 'hard', 'How does the Python GIL affect multithreading?'),
('Technical', 'Web Developer', 'medium', 'What is the difference between GET and POST requests?'),
('Behavioral', 'General', 'medium', 'Tell me about a time you failed and what you learned.');
-- Admin user is created with:  flask seed-admin
