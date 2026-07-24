const express = require('express');
const { dbAll, dbGet, dbRun } = require('../db');
const { authenticateToken, requireRole } = require('../middleware/auth');

const router = express.Router();

// GET /api/users/profile (mi perfil)
router.get('/profile', authenticateToken, async (req, res, next) => {
  try {
    const user = await dbGet('SELECT id, email, name, role, created_at FROM users WHERE id = ?', [req.user.id]);

    if (!user) {
      return res.status(404).json({ error: 'Usuario no encontrado' });
    }

    res.json({ user });
  } catch (err) {
    next(err);
  }
});

// GET /api/users (admin: listar todos)
router.get('/', authenticateToken, requireRole(['admin']), async (req, res, next) => {
  try {
    const users = await dbAll(
      'SELECT id, email, name, role, created_at FROM users ORDER BY created_at DESC'
    );

    res.json({ users, total: users.length });
  } catch (err) {
    next(err);
  }
});

// GET /api/users/:id (admin: ver usuario específico)
router.get('/:id', authenticateToken, requireRole(['admin']), async (req, res, next) => {
  try {
    const user = await dbGet(
      'SELECT id, email, name, role, created_at FROM users WHERE id = ?',
      [req.params.id]
    );

    if (!user) {
      return res.status(404).json({ error: 'Usuario no encontrado' });
    }

    res.json({ user });
  } catch (err) {
    next(err);
  }
});

// PUT /api/users/:id (admin: actualizar usuario)
router.put('/:id', authenticateToken, requireRole(['admin']), async (req, res, next) => {
  try {
    const { name, role } = req.body;
    const userId = req.params.id;

    await dbRun(
      'UPDATE users SET name = ?, role = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
      [name || null, role || null, userId]
    );

    const user = await dbGet('SELECT id, email, name, role FROM users WHERE id = ?', [userId]);

    res.json({ message: 'Usuario actualizado', user });
  } catch (err) {
    next(err);
  }
});

// DELETE /api/users/:id (admin: eliminar usuario)
router.delete('/:id', authenticateToken, requireRole(['admin']), async (req, res, next) => {
  try {
    const userId = req.params.id;

    if (userId == req.user.id) {
      return res.status(400).json({ error: 'No puedes eliminar tu propia cuenta' });
    }

    await dbRun('DELETE FROM users WHERE id = ?', [userId]);

    res.json({ message: 'Usuario eliminado' });
  } catch (err) {
    next(err);
  }
});

module.exports = router;
