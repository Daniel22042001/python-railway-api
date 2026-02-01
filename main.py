from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from contextlib import contextmanager

app = FastAPI(
    title="API Railway PostgreSQL",
    description="API básica con FastAPI y PostgreSQL para Railway",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuración de base de datos
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/railway_db")

# Convertir formato Railway si es necesario
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

@contextmanager
def get_db_connection():
    """Context manager para manejar conexiones a la base de datos"""
    conn = psycopg2.connect(DATABASE_URL)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def get_db_cursor():
    """Dependency para obtener cursor de base de datos"""
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        try:
            yield cursor
        finally:
            cursor.close()

# Modelos Pydantic
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True

# Inicializar base de datos
@app.on_event("startup")
async def startup():
    """Crear tabla de productos si no existe"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT,
                    price DECIMAL(10, 2) NOT NULL,
                    stock INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.close()
            print("✅ Database connected and table created successfully")
    except Exception as e:
        print(f"⚠️  Warning: Could not connect to database on startup: {e}")
        print("⚠️  Make sure to add PostgreSQL database in Railway")

# Endpoints
@app.get("/")
async def root():
    """Endpoint de bienvenida"""
    return {
        "message": "API PostgreSQL en Railway",
        "status": "online",
        "endpoints": {
            "products": "/api/products",
            "health": "/health",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    """Health check para Railway"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            cursor.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {str(e)}")

@app.get("/api/products", response_model=List[Product])
async def get_products():
    """Obtener todos los productos"""
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("SELECT id, name, description, price, stock FROM products ORDER BY id")
        products = cursor.fetchall()
        cursor.close()
    return products

@app.get("/api/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Obtener un producto por ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute(
            "SELECT id, name, description, price, stock FROM products WHERE id = %s",
            (product_id,)
        )
        product = cursor.fetchone()
        cursor.close()
    
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product

@app.post("/api/products", response_model=Product, status_code=201)
async def create_product(product: ProductCreate):
    """Crear un nuevo producto"""
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute(
            """
            INSERT INTO products (name, description, price, stock)
            VALUES (%s, %s, %s, %s)
            RETURNING id, name, description, price, stock
            """,
            (product.name, product.description, product.price, product.stock)
        )
        new_product = cursor.fetchone()
        cursor.close()
    return new_product

@app.put("/api/products/{product_id}", response_model=Product)
async def update_product(product_id: int, product: ProductUpdate):
    """Actualizar un producto existente"""
    # Verificar si el producto existe
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("SELECT id FROM products WHERE id = %s", (product_id,))
        if not cursor.fetchone():
            cursor.close()
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        
        # Construir query de actualización dinámicamente
        update_fields = []
        values = []
        
        if product.name is not None:
            update_fields.append("name = %s")
            values.append(product.name)
        if product.description is not None:
            update_fields.append("description = %s")
            values.append(product.description)
        if product.price is not None:
            update_fields.append("price = %s")
            values.append(product.price)
        if product.stock is not None:
            update_fields.append("stock = %s")
            values.append(product.stock)
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No hay campos para actualizar")
        
        values.append(product_id)
        query = f"UPDATE products SET {', '.join(update_fields)} WHERE id = %s RETURNING id, name, description, price, stock"
        
        cursor.execute(query, values)
        updated_product = cursor.fetchone()
        cursor.close()
    
    return updated_product

@app.delete("/api/products/{product_id}")
async def delete_product(product_id: int):
    """Eliminar un producto"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id = %s RETURNING id", (product_id,))
        deleted = cursor.fetchone()
        cursor.close()
    
    if not deleted:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    return {"message": "Producto eliminado exitosamente", "id": product_id}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
