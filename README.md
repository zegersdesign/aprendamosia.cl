# AprendamosIA v2 - Full Stack

Plataforma educativa de IA en español con backend Node.js, autenticación JWT, y pagos con Mercado Pago.

## 📁 Estructura del Proyecto

```
aprendamosia/
├── index.html              # Frontend (landing + dashboard)
├── backend/                # API Node.js/Express
│   ├── server.js
│   ├── db.js
│   ├── package.json
│   ├── .env.example
│   ├── middleware/
│   ├── routes/
│   └── controllers/
├── .gitignore
└── README.md
```

## 🚀 Quick Start

### Frontend (ya está online)
```bash
# El frontend está en: https://aprendamosia.cl
# Archivo: index.html (sube con el servidor)
```

### Backend (local en desarrollo)

#### 1. Setup
```bash
cd backend
cp .env.example .env
npm install
```

#### 2. Configurar `.env`
```bash
NODE_ENV=development
PORT=3001
JWT_SECRET=mi_clave_super_secreta
FRONTEND_URL=http://localhost:5173
```

#### 3. Ejecutar
```bash
npm start          # Producción
npm run dev        # Desarrollo (con --watch)
```

#### 4. Verificar
```bash
curl http://localhost:3001/api/health
# Response: {"status":"OK","timestamp":"2026-07-24T..."}
```

## 📡 API Endpoints

### Autenticación
```bash
# Registrarse
POST /api/auth/register
{
  "email": "alumno@test.cl",
  "password": "test123456",
  "name": "Juan Pérez",
  "role": "alumno"
}

# Login
POST /api/auth/login
{
  "email": "alumno@test.cl",
  "password": "test123456"
}

# Verificar token
GET /api/auth/me
Authorization: Bearer <token>
```

### Usuarios
```bash
# Mi perfil
GET /api/users/profile
Authorization: Bearer <token>

# Listar usuarios (admin)
GET /api/users
Authorization: Bearer <token>

# Ver usuario (admin)
GET /api/users/:id
Authorization: Bearer <token>

# Actualizar (admin)
PUT /api/users/:id
Authorization: Bearer <token>
```

## 🔐 Roles y Permisos

| Rol | Permisos |
|-----|----------|
| **alumno** | Ver cursos, comprar, progresar |
| **profesor** | Crear cursos, ver stats |
| **admin** | Gestionar todo, usuarios, transacciones |

## 🛠️ Tech Stack

- **Frontend:** HTML5 + CSS3 + Vanilla JS
- **Backend:** Node.js + Express
- **Database:** SQLite (dev) / PostgreSQL (prod)
- **Auth:** JWT (7 días expiration)
- **Password:** bcryptjs (hash seguro)
- **Payments:** Mercado Pago API (en progreso)

## 📦 Dependencias del Backend

```json
{
  "express": "^4.18.2",
  "bcryptjs": "^2.4.3",
  "jsonwebtoken": "^9.1.2",
  "sqlite3": "^5.1.6",
  "cors": "^2.8.5",
  "axios": "^1.6.2",
  "dotenv": "^16.3.1"
}
```

## 🔄 Git Workflow

```bash
# Inicializar repo (si no existe)
git init

# Agregar todo
git add .

# Commit inicial
git commit -m "Initial commit: Backend + Frontend Auth"

# Crear repo en GitHub y pushear
git remote add origin https://github.com/tu-usuario/aprendamosia.git
git branch -M main
git push -u origin main
```

## 🚧 Próximas Fases

- [ ] FASE 2: Sistema de Roles Avanzado
- [ ] FASE 3: Integración Mercado Pago + QR
- [ ] FASE 4: Dashboard API (Alumno/Profesor/Admin)
- [ ] FASE 5: Frontend Integration

## 📝 Notas

- JWT expires en 7 días
- Contraseñas mínimo 8 caracteres
- Email debe ser único
- Base de datos SQLite se crea automáticamente en `backend/aprendamosia.db`

## 👤 Autor

Pato Berrrios

## 📄 Licencia

MIT
