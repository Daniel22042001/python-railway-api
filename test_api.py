import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    print("🧪 Probando API Python - Railway\n")
    
    # Test 1: Health check
    print("1️⃣ Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
    except Exception as e:
        print(f"   ❌ Error: {e}\n")
        return
    
    # Test 2: Root endpoint
    print("2️⃣ Root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 3: Crear producto
    print("3️⃣ Crear producto...")
    new_product = {
        "name": "Laptop Dell XPS 15",
        "description": "Laptop de alto rendimiento con procesador Intel i7",
        "price": 1499.99,
        "stock": 5
    }
    response = requests.post(f"{BASE_URL}/api/products", json=new_product)
    print(f"   Status: {response.status_code}")
    created_product = response.json()
    print(f"   Response: {json.dumps(created_product, indent=2)}\n")
    product_id = created_product['id']
    
    # Test 4: Obtener todos los productos
    print("4️⃣ Listar todos los productos...")
    response = requests.get(f"{BASE_URL}/api/products")
    print(f"   Status: {response.status_code}")
    print(f"   Total productos: {len(response.json())}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 5: Obtener producto por ID
    print(f"5️⃣ Obtener producto ID {product_id}...")
    response = requests.get(f"{BASE_URL}/api/products/{product_id}")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 6: Actualizar producto
    print(f"6️⃣ Actualizar producto ID {product_id}...")
    update_data = {
        "price": 1399.99,
        "stock": 10
    }
    response = requests.put(f"{BASE_URL}/api/products/{product_id}", json=update_data)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 7: Crear más productos
    print("7️⃣ Crear productos adicionales...")
    additional_products = [
        {
            "name": "Mouse Logitech MX Master 3",
            "description": "Mouse inalámbrico ergonómico",
            "price": 99.99,
            "stock": 20
        },
        {
            "name": "Teclado Mecánico Keychron K2",
            "description": "Teclado mecánico inalámbrico compacto",
            "price": 89.99,
            "stock": 15
        }
    ]
    
    for product in additional_products:
        response = requests.post(f"{BASE_URL}/api/products", json=product)
        print(f"   ✅ Creado: {product['name']} (ID: {response.json()['id']})")
    print()
    
    # Test 8: Listar todos los productos nuevamente
    print("8️⃣ Listar todos los productos actualizado...")
    response = requests.get(f"{BASE_URL}/api/products")
    print(f"   Status: {response.status_code}")
    print(f"   Total productos: {len(response.json())}")
    for product in response.json():
        print(f"   - {product['name']}: ${product['price']} (Stock: {product['stock']})")
    print()
    
    # Test 9: Eliminar producto
    print(f"9️⃣ Eliminar producto ID {product_id}...")
    response = requests.delete(f"{BASE_URL}/api/products/{product_id}")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 10: Verificar eliminación
    print(f"🔟 Verificar que producto ID {product_id} fue eliminado...")
    response = requests.get(f"{BASE_URL}/api/products/{product_id}")
    print(f"   Status: {response.status_code}")
    if response.status_code == 404:
        print(f"   ✅ Producto eliminado correctamente\n")
    else:
        print(f"   ❌ Error: Producto aún existe\n")
    
    print("✅ Pruebas completadas!")
    print("\n📚 Documentación disponible en:")
    print(f"   - Swagger UI: {BASE_URL}/docs")
    print(f"   - ReDoc: {BASE_URL}/redoc")

if __name__ == "__main__":
    test_api()
