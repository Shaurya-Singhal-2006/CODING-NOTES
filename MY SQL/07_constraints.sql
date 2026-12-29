-- 07 Constraints

-- NOT NULL requires a value.

-- UNIQUE prevents duplicate non-NULL values.

-- PRIMARY KEY identifies each row.
-- PRIMARY KEY(id, name) makes each pair unique.

-- FOREIGN KEY links related rows.
-- FOREIGN KEY (cust_id) REFERENCES customer(id)

-- DEFAULT fills in a missing value when you omit the column.

-- CHECK tests a rule before saving a row.
-- CONSTRAINT age_check CHECK (age >= 18 AND city = 'Delhi')
