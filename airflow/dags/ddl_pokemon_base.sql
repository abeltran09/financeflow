DROP TABLE IF EXISTS pokemon_base;
CREATE TABLE IF NOT EXISTS pokemon_base (
            id INT PRIMARY KEY,
            name TEXT,
            height INT,
            weight INT,
            base_experience INT,
            type_1 TEXT,
            type_2 TEXT,
            hp INT,
            attack INT,
            defense INT,
            special_attack INT,
            special_defense INT,
            speed INT,
            sprite_url TEXT
);