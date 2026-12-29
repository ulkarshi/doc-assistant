CREATE TABLE categories (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE documents (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    kind TEXT NOT NULL CHECK (kind IN ('txt', 'pdf')),
    words INTEGER NOT NULL CHECK (words >= 0),
    content TEXT NOT NULL,
    category_id INTEGER REFERENCES categories (id),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
