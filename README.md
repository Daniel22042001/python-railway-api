# API Python con PostgreSQL para Railway

API RESTful básica construida con FastAPI y PostgreSQL, lista para desplegar en Railway.

## 🚀 Características

- **FastAPI**: Framework moderno y rápido para crear APIs
- **PostgreSQL**: Base de datos relacional
- **CRUD completo**: Operaciones Create, Read, Update, Delete para productos
- **Documentación automática**: Swagger UI en `/docs`
- **Health checks**: Endpoint `/health` para monitoreo
- **CORS habilitado**: Permite peticiones desde cualquier origen

## 📋 Requisitos previos

- Python 3.9 o superior
- PostgreSQL (para desarrollo local)
- Cuenta en Railway

## 🛠️ Instalación local

1. **Clonar o extraer el proyecto**

2. **Crear entorno virtual**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```bash
cp .env.example .env
# Editar .env con tus credenciales de PostgreSQL local
```

5. **Ejecutar la aplicación**
```bash
python main.py
```

La API estará disponible en `http://localhost:8000`

## 🌐 Desplegar en Railway

### Opción 1: Desde GitHub (Recomendado)

1. **Subir el código a GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <tu-repo-url>
   git push -u origin main
   ```

2. **Crear proyecto en Railway**
   - Ve a [Railway.app](https://railway.app)
   - Click en "New Project"
   - Selecciona "Deploy from GitHub repo"
   - Selecciona tu repositorio

3. **Agregar PostgreSQL**
   - En tu proyecto Railway, click en "+ New"
   - Selecciona "Database" → "PostgreSQL"
   - Railway automáticamente creará la variable `DATABASE_URL`

4. **Configurar variables de entorno**
   - Railway detectará automáticamente el `Procfile`
   - La variable `PORT` se asigna automáticamente
   - La variable `DATABASE_URL` se conecta automáticamente al PostgreSQL

5. **Desplegar**
   - Railway desplegará automáticamente
   - Obtendrás una URL pública como `https://tu-app.up.railway.app`

### Opción 2: Desde Railway CLI

1. **Instalar Railway CLI**
```bash
npm i -g @railway/cli
```

2. **Login en Railway**
```bash
railway login
```

3. **Inicializar proyecto**
```bash
railway init
```

4. **Agregar PostgreSQL**
```bash
railway add
# Seleccionar PostgreSQL
```

5. **Desplegar**
```bash
railway up
```

## 📚 Endpoints disponibles

### Raíz
- `GET /` - Información de la API

### Health Check
- `GET /health` - Verificar estado de la API y base de datos

### Productos
- `GET /api/products` - Listar todos los productos
- `GET /api/products/{id}` - Obtener un producto por ID
- `POST /api/products` - Crear nuevo producto
- `PUT /api/products/{id}` - Actualizar producto
- `DELETE /api/products/{id}` - Eliminar producto

### Documentación
- `GET /docs` - Swagger UI (documentación interactiva)
- `GET /redoc` - ReDoc (documentación alternativa)

## 📝 Ejemplo de uso

### Crear un producto
```bash
curl -X POST "https://tu-app.up.railway.app/api/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "Laptop gaming de alto rendimiento",
    "price": 1200.00,
    "stock": 10
  }'
```

### Obtener todos los productos
```bash
curl "https://tu-app.up.railway.app/api/products"
```

### Actualizar un producto
```bash
curl -X PUT "https://tu-app.up.railway.app/api/products/1" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 1100.00,
    "stock": 15
  }'
```

### Eliminar un producto
```bash
curl -X DELETE "https://tu-app.up.railway.app/api/products/1"
```

## 🔧 Estructura del proyecto

```
python-railway-api/
├── main.py              # Aplicación principal
├── requirements.txt     # Dependencias Python
├── Procfile            # Comando para Railway
├── .env.example        # Variables de entorno ejemplo
├── .gitignore          # Archivos ignorados por git
└── README.md           # Este archivo
```

## 🐛 Troubleshooting

### Error de conexión a PostgreSQL
- Verifica que la variable `DATABASE_URL` esté configurada correctamente
- En Railway, asegúrate de que el servicio PostgreSQL esté corriendo
- Revisa los logs en Railway Dashboard

### La aplicación no inicia
- Verifica que el `Procfile` esté en la raíz del proyecto
- Asegúrate de que `requirements.txt` tenga todas las dependencias
- Revisa los logs de build en Railway

### Error de puerto
- Railway asigna automáticamente el puerto mediante la variable `$PORT`
- No es necesario configurar manualmente el puerto

## 📦 Tecnologías utilizadas

- **FastAPI**: Framework web
- **Uvicorn**: Servidor ASGI
- **PostgreSQL**: Base de datos
- **psycopg2**: Adaptador PostgreSQL para Python
- **Pydantic**: Validación de datos

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

## 👨‍💻 Autor

Creado como proyecto de ejemplo para despliegue en Railway.
