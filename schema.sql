CREATE TABLE IF NOT EXISTS ingredients (
    ingredient_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    unit TEXT NOT NULL,
    current_stock REAL NOT NULL DEFAULT 0,
    cost_per_unit REAL NOT NULL DEFAULT 0,
    minimum_stock REAL NOT NULL DEFAULT 0,

    CHECK (current_stock >= 0),
    CHECK (cost_per_unit >= 0)
);

CREATE TABLE IF NOT EXISTS recipes (
    recipe_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    selling_price REAL NOT NULL,
    CHECK (selling_price >= 0)
);

CREATE TABLE IF NOT EXISTS recipe_ingredients (
    recipe_id INTEGER,
    ingredient_id INTEGER,
    quantity REAL NOT NULL,

    PRIMARY KEY (recipe_id, ingredient_id),
    FOREIGN KEY (recipe_id)
        REFERENCES recipes(recipe_id),
    FOREIGN KEY (ingredient_id)
        REFERENCES ingredients(ingredient_id),

    CHECK (quantity > 0)
);