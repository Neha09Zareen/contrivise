import sqlite3

conn = sqlite3.connect("data/contrivise.db")   # makes the file if it doesn't exist
conn.execute("PRAGMA foreign_keys = ON")  # makes SQLite enforce the links

conn.execute("""
CREATE TABLE IF NOT EXISTS repos (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name    TEXT NOT NULL UNIQUE,
    language     TEXT,
    stars        INTEGER DEFAULT 0,
    health_score REAL
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS issues (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    repo_id          INTEGER NOT NULL,
    title            TEXT NOT NULL,
    url              TEXT NOT NULL UNIQUE,
    difficulty       TEXT,
    is_stale         INTEGER DEFAULT 0,
    last_activity_at TEXT,
    FOREIGN KEY (repo_id) REFERENCES repos(id)
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS skills(
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    name            TEXT NOT NULL UNIQUE
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS issue_skills(
    issue_id        INTEGER NOT NULL,
    skill_id        INTEGER NOT NULL,
    confidence      REAL,
    PRIMARY KEY (issue_id, skill_id),
    FOREIGN KEY (issue_id) REFERENCES issues(id),
    FOREIGN KEY (skill_id) REFERENCES skills(id)
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS users(
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    github_username     TEXT UNIQUE,
    experience_level    TEXT NOT NULL,
    hours_per_week      INTEGER NOT NULL,
    goal                TEXT
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS user_skills(
    user_id         INTEGER NOT NULL,
    skill_id        INTEGER NOT NULL,
    level           TEXT NOT NULL,
    source          TEXT,
    PRIMARY KEY (user_id, skill_id),
    FOREIGN KEY (user_id) REFERENCES users(id)
    FOREIGN KEY (skill_id) REFERENCES skills(id)
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS user_interests(
    user_id         INTEGER NOT NULL,
    topic           TEXT NOT NULL,
    PRIMARY KEY (user_id, topic),
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS saved_issues(
    user_id         INTEGER NOT NULL,
    issue_id        INTEGER NOT NULL,
    status          TEXT NOT NULL,
    PRIMARY KEY (user_id, issue_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (issue_id) REFERENCES issues(id)
)
""")

tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print(tables)

print(conn.execute("PRAGMA foreign_keys").fetchone())
conn.commit()
conn.close()
print("Tables created")