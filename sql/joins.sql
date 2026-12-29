-- 1. Belge ve kategorisi
SELECT d.name, c.name AS category
FROM documents d
JOIN categories c ON c.id = d.category_id;

-- 2. Tüm belgeler
SELECT d.name, c.name AS category
FROM documents d
LEFT JOIN categories c ON c.id = d.category_id;

-- 3. Sadece FAQ belgeleri
SELECT d.name, d.words
FROM documents d
JOIN categories c ON c.id = d.category_id
WHERE c.name = 'FAQ';

-- 4. Kategorisi olmayan belgeler
SELECT d.name
FROM documents d
LEFT JOIN categories c ON c.id = d.category_id
WHERE c.id IS NULL;

-- 5. Belgesi olmayan kategoriler
SELECT c.name
FROM categories c
LEFT JOIN documents d ON d.category_id = c.id
WHERE d.id IS NULL;


-- 6.practice non-ai
SELECT d.name, c.name AS category
FROM documents d
LEFT JOIN categories c ON c.id = d.category_id
WHERE d.words > 500
ORDER BY d.words DESC;