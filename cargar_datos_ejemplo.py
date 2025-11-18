# cargar_datos_ejemplo.py
# ===================================================================
# Script para cargar datos de prueba en la aplicación 'tienda'
# Ejecutar con: python cargar_datos_ejemplo.py
# ===================================================================

import os
import django
from decimal import Decimal

# ====== CONFIGURAR DJANGO ======
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema_tienda.settings')
django.setup()

# ====== IMPORTACIONES ======
from tienda.models import Categoria, Proveedor, Cliente, Producto
from django.contrib.auth.models import User

print("\n--- 🚀 INICIALIZANDO CARGA DE DATOS DE EJEMPLO ---\n")

# ==========================
# 1️⃣ Crear Categorías
# ==========================
print("📦 Creando Categorías...")
categorias = [
    ("Electrónica", "Dispositivos y accesorios digitales."),
    ("Ropa", "Artículos de vestir para todas las edades."),
    ("Hogar", "Artículos para decoración y cocina."),
]

for nombre, descripcion in categorias:
    cat, creado = Categoria.objects.get_or_create(nombre=nombre, defaults={"descripcion": descripcion})
    if creado:
        print(f"✅ Categoría creada: {nombre}")
    else:
        print(f"ℹ️ Categoría existente: {nombre}")

# ==========================
# 2️⃣ Crear Proveedores
# ==========================
print("\n🏢 Creando Proveedores...")
proveedores = [
    {
        "nombre": "Juan Pérez",
        "empresa": "TechSupply Corp",
        "telefono": "662-123-4567",
        "email": "contacto@techsupply.com",
        "direccion": "Calle A #123, Hermosillo",
    },
    {
        "nombre": "Laura Gómez",
        "empresa": "Moda Express S.A.",
        "telefono": "662-987-6543",
        "email": "laura@modaxpress.com",
        "direccion": "Av. B #456, Guaymas",
    },
]

for data in proveedores:
    prov, creado = Proveedor.objects.get_or_create(nombre=data["nombre"], defaults=data)
    if creado:
        print(f"✅ Proveedor creado: {data['nombre']}")
    else:
        print(f"ℹ️ Proveedor existente: {data['nombre']}")

# ==========================
# 3️⃣ Crear Clientes
# ==========================
print("\n👤 Creando Clientes...")
clientes = [
    {
        "nombre": "Carlos",
        "apellido": "López",
        "email": "carlos.cliente@uth.edu.mx",
        "telefono": "662-555-1111",
        "direccion": "Residencial C, #789",
    },
    {
        "nombre": "María",
        "apellido": "García",
        "email": "maria.test@uth.edu.mx",
        "telefono": "662-555-2222",
        "direccion": "Colonia D, #101",
    },
]

for data in clientes:
    cli, creado = Cliente.objects.get_or_create(email=data["email"], defaults=data)
    if creado:
        print(f"✅ Cliente creado: {data['nombre']} {data['apellido']}")
    else:
        print(f"ℹ️ Cliente existente: {data['nombre']} {data['apellido']}")

# ==========================
# 4️⃣ Obtener usuario administrador (si existe)
# ==========================
try:
    creador = User.objects.get(username="admin1")
except User.DoesNotExist:
    try:
        creador = User.objects.get(username="admin")
    except User.DoesNotExist:
        creador = None

# ==========================
# 5️⃣ Crear Productos
# ==========================
print("\n🏢 Creando Proveedores...")
proveedores = [
    {
        "nombre": "Juan Pérez",
        "empresa": "TechSupply Corp",
        "telefono": "662-123-4567",
        "email": "contacto@techsupply.com",
        "direccion": "Calle A #123, Hermosillo",
    },
    {
        "nombre": "Laura Gómez",
        "empresa": "Moda Express S.A.",
        "telefono": "662-987-6543",
        "email": "laura@modaxpress.com",
        "direccion": "Av. B #456, Guaymas",
    },
]

for data in proveedores:
    prov, creado = Proveedor.objects.update_or_create(
        nombre=data["nombre"],     # campo para identificar al proveedor
        defaults=data              # datos que se actualizan o crean
    )
    if creado:
        print(f"✅ Proveedor creado: {data['nombre']}")
    else:
        print(f"🔄 Proveedor actualizado: {data['nombre']}")

print("\n🎉 --- CARGA DE DATOS DE EJEMPLO FINALIZADA CON ÉXITO ---\n")
