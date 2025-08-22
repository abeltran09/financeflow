DROP TABLE IF EXISTS pokemon_moves;
CREATE TABLE IF NOT EXISTS pokemon_moves (
    id SERIAL PRIMARY KEY,
    pokemon_id INT,
    move_name TEXT,
    level_learned_at INT,
    learn_method TEXT,
    version TEXT
);