-- Création de la table des tâches
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT UNIQUE NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Index pour améliorer les performances sur le titre
CREATE INDEX IF NOT EXISTS idx_tasks_title ON tasks(title);

-- Index pour les recherches par date
CREATE INDEX IF NOT EXISTS idx_tasks_created_at ON tasks(created_at);