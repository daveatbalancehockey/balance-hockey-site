-- Signups from the landing page forms
CREATE TABLE IF NOT EXISTS signups (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  form TEXT NOT NULL,              -- 'mailing_list' or 'coach_application'
  first_name TEXT,
  last_name TEXT,
  email TEXT NOT NULL,
  phone TEXT,
  data TEXT,                       -- remaining form fields as JSON
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_signups_form ON signups(form, created_at);
