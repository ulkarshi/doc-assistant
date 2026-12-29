TRUNCATE documents, categories RESTART IDENTITY;

INSERT INTO categories (name)
VALUES ('Terms'), ('FAQ'), ('Policy'), ('Guide');

INSERT INTO documents (name, kind, words, content, category_id) VALUES
  ('card_terms.pdf',     'pdf', 1200, 'card fees and limits', 1),
  ('account_terms.txt',  'txt',  800, 'account rules',        1),
  ('card_faq.txt',       'txt',  450, 'how to block a card',  2),
  ('app_faq.txt',        'txt',  300, 'how to reset a password', 2),
  ('privacy_policy.pdf', 'pdf', 2000, 'how data is stored',   3),
  ('draft_notes.txt',    'txt',   90, 'unfinished notes',     NULL);