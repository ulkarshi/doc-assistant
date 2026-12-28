CREATE TABLE notes (
  title TEXT,
  pages INTEGER,
  author TEXT
);

INSERT INTO notes VALUES
  ('Card FAQ', 3, 'Aysel'),
  ('Privacy policy', 12, 'Murad'),
  ('Draft', 1, NULL);

-- 1. 3 sayfadan kısa olanlar
SELECT * FROM notes WHERE pages < 3;

-- 2. Yazarı bilinenler
SELECT * FROM notes WHERE author IS NOT NULL;

-- 3. Başlığı P ile başlayanlar (büyük/küçük harf duyarsız)
SELECT * FROM notes WHERE title ILIKE 'P%';

-- Temizlik (istediğinde çalıştır)
-- DROP TABLE notes;

SELECT title FROM notes WHERE title ILIKE '%faq%';

SELECT title FROM notes WHERE author IS NULL;	

SELECT title, pages FROM notes ORDER BY pages DESC LIMIT 2;

SELECT title FROM notes WHERE pages > 2 AND author = 'Murad';