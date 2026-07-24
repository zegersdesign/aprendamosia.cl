const errorHandler = (err, req, res, next) => {
  console.error('❌ Error:', err.message);

  if (err.message.includes('UNIQUE constraint failed')) {
    return res.status(400).json({ error: 'Este email ya está registrado' });
  }

  if (err.message.includes('FOREIGN KEY constraint failed')) {
    return res.status(400).json({ error: 'Referencia inválida' });
  }

  res.status(err.statusCode || 500).json({
    error: err.message || 'Error interno del servidor'
  });
};

module.exports = { errorHandler };
