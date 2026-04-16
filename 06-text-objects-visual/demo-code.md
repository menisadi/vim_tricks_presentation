// Task Management API — practice text objects on real code

const express = require("express");
const { Pool } = require("pg");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");

const pool = new Pool({
    host: process.env.DB_HOST || "localhost",
    port: parseInt(process.env.DB_PORT || "5432"),
    database: process.env.DB_NAME || "taskmanager",
    user: process.env.DB_USER || "admin",
    password: process.env.DB_PASS || "secret",
    max: 20,
    idleTimeoutMillis: 30000,
});

const JWT_SECRET = process.env.JWT_SECRET || "change-me-in-production";

// Middleware: verify JWT token
function authenticate(req, res, next) {
    const header = req.headers["authorization"];
    if (!header || !header.startsWith("Bearer ")) {
        return res.status(401).json({ error: "Missing or invalid token" });
    }
    const token = header.slice(7);
    try {
        const payload = jwt.verify(token, JWT_SECRET);
        req.userId = payload.userId;
        next();
    } catch (err) {
        return res.status(401).json({ error: "Token expired or invalid" });
    }
}

// POST /api/auth/register
async function registerUser(req, res) {
    const { username, email, password } = req.body;
    if (!username || !email || !password) {
        return res.status(400).json({
            error: "All fields are required",
            fields: ["username", "email", "password"],
        });
    }
    try {
        const hash = await bcrypt.hash(password, 12);
        const result = await pool.query(
            "INSERT INTO users (username, email, password_hash) VALUES ($1, $2, $3) RETURNING id, username, email",
            [username, email, hash]
        );
        const user = result.rows[0];
        const token = jwt.sign({ userId: user.id }, JWT_SECRET, {
            expiresIn: "7d",
        });
        res.status(201).json({ user, token });
    } catch (err) {
        if (err.code === "23505") {
            return res.status(409).json({ error: "Username or email already exists" });
        }
        res.status(500).json({ error: "Internal server error" });
    }
}

// GET /api/tasks
async function listTasks(req, res) {
    const { status, priority, search } = req.query;
    let query = "SELECT * FROM tasks WHERE user_id = $1";
    const params = [req.userId];
    let paramIndex = 2;

    if (status && ["todo", "in_progress", "done"].includes(status)) {
        query += ` AND status = $${paramIndex++}`;
        params.push(status);
    }
    if (priority && ["low", "medium", "high", "critical"].includes(priority)) {
        query += ` AND priority = $${paramIndex++}`;
        params.push(priority);
    }
    if (search) {
        query += ` AND (title ILIKE $${paramIndex} OR description ILIKE $${paramIndex})`;
        params.push(`%${search}%`);
        paramIndex++;
    }

    query += " ORDER BY created_at DESC LIMIT 50";

    try {
        const result = await pool.query(query, params);
        res.json({
            tasks: result.rows,
            count: result.rows.length,
            filters: { status, priority, search },
        });
    } catch (err) {
        console.error("Failed to list tasks:", err.message);
        res.status(500).json({ error: "Failed to retrieve tasks" });
    }
}

// POST /api/tasks
async function createTask(req, res) {
    const { title, description, priority, due_date, tags } = req.body;
    if (!title || title.trim().length === 0) {
        return res.status(400).json({ error: "Title is required" });
    }
    const validPriorities = ["low", "medium", "high", "critical"];
    const taskPriority = validPriorities.includes(priority) ? priority : "medium";

    try {
        const result = await pool.query(
            `INSERT INTO tasks (user_id, title, description, priority, due_date, tags)
             VALUES ($1, $2, $3, $4, $5, $6)
             RETURNING *`,
            [req.userId, title.trim(), description || "", taskPriority, due_date || null, tags || []]
        );
        res.status(201).json({ task: result.rows[0] });
    } catch (err) {
        console.error("Failed to create task:", err.message);
        res.status(500).json({ error: "Failed to create task" });
    }
}

// PUT /api/tasks/:id
async function updateTask(req, res) {
    const { id } = req.params;
    const updates = req.body;
    const allowedFields = ["title", "description", "status", "priority", "due_date", "tags"];
    const setClauses = [];
    const values = [id, req.userId];
    let paramIndex = 3;

    for (const [key, value] of Object.entries(updates)) {
        if (allowedFields.includes(key)) {
            setClauses.push(`${key} = $${paramIndex++}`);
            values.push(value);
        }
    }

    if (setClauses.length === 0) {
        return res.status(400).json({ error: "No valid fields to update" });
    }

    try {
        const query = `UPDATE tasks SET ${setClauses.join(", ")}, updated_at = NOW()
                        WHERE id = $1 AND user_id = $2 RETURNING *`;
        const result = await pool.query(query, values);
        if (result.rows.length === 0) {
            return res.status(404).json({ error: "Task not found" });
        }
        res.json({ task: result.rows[0] });
    } catch (err) {
        console.error("Failed to update task:", err.message);
        res.status(500).json({ error: "Failed to update task" });
    }
}

// DELETE /api/tasks/:id
async function deleteTask(req, res) {
    const { id } = req.params;
    try {
        const result = await pool.query(
            "DELETE FROM tasks WHERE id = $1 AND user_id = $2 RETURNING id, title",
            [id, req.userId]
        );
        if (result.rows.length === 0) {
            return res.status(404).json({ error: "Task not found" });
        }
        res.json({ deleted: result.rows[0], message: "Task deleted successfully" });
    } catch (err) {
        res.status(500).json({ error: "Failed to delete task" });
    }
}

// Wire up routes
const app = express();
app.use(express.json());

app.post("/api/auth/register", registerUser);
app.get("/api/tasks", authenticate, listTasks);
app.post("/api/tasks", authenticate, createTask);
app.put("/api/tasks/:id", authenticate, updateTask);
app.delete("/api/tasks/:id", authenticate, deleteTask);

const PORT = parseInt(process.env.PORT || "3000");
app.listen(PORT, () => {
    console.log(`Task Manager API running on port ${PORT}`);
});
