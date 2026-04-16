# Test Fixture Data — Needs Sequential IDs
#
# TASK 1: Use a macro to add sequential IDs (Yp + Ctrl-A approach)
#         Start with 1, then:  qqYp<C-A>q  then  20@q
#
# TASK 2: Add sequential test_user IDs to each fixture line below.
#         Record a macro that goes to the ID field and increments it.

# --- Fixtures needing sequential numbering ---

INSERT INTO users (id, name, email, role) VALUES (0, 'Alice Chen', 'alice@example.com', 'admin');
INSERT INTO users (id, name, email, role) VALUES (0, 'Bob Kumar', 'bob@example.com', 'editor');
INSERT INTO users (id, name, email, role) VALUES (0, 'Carol Reyes', 'carol@example.com', 'viewer');
INSERT INTO users (id, name, email, role) VALUES (0, 'Dan Okafor', 'dan@example.com', 'editor');
INSERT INTO users (id, name, email, role) VALUES (0, 'Eve Johansson', 'eve@example.com', 'admin');
INSERT INTO users (id, name, email, role) VALUES (0, 'Frank Muller', 'frank@example.com', 'viewer');
INSERT INTO users (id, name, email, role) VALUES (0, 'Grace Park', 'grace@example.com', 'editor');
INSERT INTO users (id, name, email, role) VALUES (0, 'Hank Petrov', 'hank@example.com', 'viewer');
INSERT INTO users (id, name, email, role) VALUES (0, 'Iris Tanaka', 'iris@example.com', 'admin');
INSERT INTO users (id, name, email, role) VALUES (0, 'Jake Foster', 'jake@example.com', 'editor');
INSERT INTO users (id, name, email, role) VALUES (0, 'Kara Singh', 'kara@example.com', 'viewer');
INSERT INTO users (id, name, email, role) VALUES (0, 'Leo Rossi', 'leo@example.com', 'editor');
INSERT INTO users (id, name, email, role) VALUES (0, 'Mona Abbasi', 'mona@example.com', 'admin');
INSERT INTO users (id, name, email, role) VALUES (0, 'Nate Brooks', 'nate@example.com', 'viewer');
INSERT INTO users (id, name, email, role) VALUES (0, 'Olga Nowak', 'olga@example.com', 'editor');

# --- Price list needing $10 increments ---
# Record macro: 0f$l<C-A>j  (increment the dollar amount, move down)

item: Widget A    price: $10
item: Widget B    price: $10
item: Widget C    price: $10
item: Widget D    price: $10
item: Widget E    price: $10
item: Widget F    price: $10
item: Widget G    price: $10
item: Widget H    price: $10
item: Widget I    price: $10
item: Widget J    price: $10

# --- Blank number column to fill ---
# Use the Yp + Ctrl-A technique to generate 1..25 here:
