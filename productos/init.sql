CREATE TABLE IF NOT EXISTS productos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO productos (nombre) VALUES
    ('Refresco'),
    ('Leche'),
    ('Concha'),
    ('Jugo'),
    ('Dona'),
    ('Chicle');
