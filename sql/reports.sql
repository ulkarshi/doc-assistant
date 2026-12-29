-- 1. Kategori başına belge sayısı
SELECT c.name, COUNT(d.id) AS doc_count
FROM categories c
LEFT JOIN documents d ON d.category_id = c.id
GROUP BY c.id, c.name
ORDER BY doc_count DESC;

-- 2. Kategori başına toplam kelime
SELECT c.name, COALESCE(SUM(d.words), 0) AS total_words
FROM categories c
LEFT JOIN documents d ON d.category_id = c.id
GROUP BY c.id, c.name;

-- 3. En az 2 belgesi olan kategoriler
SELECT c.name, COUNT(*) AS doc_count
FROM categories c
JOIN documents d ON d.category_id = c.id
GROUP BY c.id, c.name
HAVING COUNT(*) >= 2;

-- 4. Dosya türüne göre ortalama uzunluk
SELECT kind, ROUND(AVG(words), 1) AS avg_words
FROM documents
GROUP BY kind;

-- 5. Genel özet
SELECT COUNT(*), SUM(words), MIN(words), MAX(words)
FROM documents;