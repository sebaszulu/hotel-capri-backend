# 🚀 Instrucciones Rápidas - Hotel Capri API

## Inicio Rápido

### 1. Activar entorno virtual
```bash
source venv/bin/activate
```

### 2. Iniciar servidor
```bash
python manage.py runserver
```

### 3. Acceder a la aplicación
- **API Base**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/
  - Usuario: `admin`
  - Contraseña: `admin123`

## 📋 Endpoints Principales

### Clientes
- `GET /api/clientes/` - Listar clientes
- `POST /api/clientes/` - Crear cliente
- `GET /api/clientes/{id}/` - Obtener cliente específico
- `PUT /api/clientes/{id}/` - Actualizar cliente
- `DELETE /api/clientes/{id}/` - Eliminar cliente

### Habitaciones
- `GET /api/habitaciones/` - Listar habitaciones
- `GET /api/habitaciones/disponibles/` - Habitaciones disponibles
- `GET /api/habitaciones/por_tipo/?tipo=suite` - Filtrar por tipo

### Reservas
- `GET /api/reservas/` - Listar reservas
- `POST /api/reservas/` - Crear reserva
- `GET /api/reservas/activas/` - Reservas confirmadas
- `POST /api/reservas/{id}/cancelar/` - Cancelar reserva

### Servicios
- `GET /api/servicios/` - Listar servicios
- `GET /api/servicios/por_precio/?precio_min=50&precio_max=200` - Por rango de precio

### Pagos
- `GET /api/pagos/` - Listar pagos
- `GET /api/pagos/exitosos/` - Pagos exitosos

## 🔧 Funcionalidades Especiales

### Filtros y Búsqueda
- **Búsqueda**: `?search=texto`
- **Filtros**: `?estado=confirmada&tipo=suite`
- **Ordenamiento**: `?ordering=-fecha_inicio`
- **Paginación**: `?page=2`

### Ejemplos de Uso

#### Crear un cliente
```bash
curl -X POST http://localhost:8000/api/clientes/ \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan",
    "apellido": "Pérez",
    "correo": "juan.perez@email.com",
    "telefono": "3001234567"
  }'
```

#### Crear una reserva
```bash
curl -X POST http://localhost:8000/api/reservas/ \
  -H "Content-Type: application/json" \
  -d '{
    "fecha_inicio": "2025-01-15",
    "fecha_fin": "2025-01-20",
    "id_cliente": 1,
    "id_habitacion": 1
  }'
```

## 🛠️ Scripts Útiles

### Crear superusuario
```bash
python manage.py createsuperuser
```

### Poblar datos de ejemplo
```bash
python populate_data.py
```

## 📊 Datos de Ejemplo Cargados

- **4 Usuarios** (admin, recepcionista, gerente, limpieza)
- **5 Clientes** con información completa
- **8 Servicios** (WiFi, desayuno, limpieza, etc.)
- **3 Habitaciones** (estándar, suite, premium)
- **3 Reservas** con pagos asociados
- **5 Dotaciones** para habitaciones

## 🔄 Cambiar a MySQL

1. Crear base de datos MySQL:
```sql
CREATE DATABASE hotel_capri24 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Configurar variables de entorno en `.env`:
```env
DB_NAME=hotel_capri24
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=3306
```

3. Cambiar configuración en `settings.py`:
```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": config('DB_NAME'),
        "USER": config('DB_USER'),
        "PASSWORD": config('DB_PASSWORD'),
        "HOST": config('DB_HOST'),
        "PORT": config('DB_PORT'),
        "OPTIONS": {"charset": "utf8mb4"},
    }
}
```

4. Ejecutar migraciones:
```bash
python manage.py migrate
```

## 🎯 Características Implementadas

✅ **CRUD completo** para todos los modelos  
✅ **API REST** con Django Rest Framework  
✅ **Filtros y búsqueda** avanzada  
✅ **Validaciones** de datos  
✅ **Panel de administración** personalizado  
✅ **Autenticación** y permisos  
✅ **Paginación** automática  
✅ **Documentación** completa  
✅ **Datos de ejemplo** incluidos  
✅ **Scripts de prueba** y utilidades  

## 🚨 Notas Importantes

- El sistema está configurado para usar SQLite por defecto
- Para producción, cambiar a MySQL y configurar `DEBUG=False`
- Las contraseñas de los usuarios de ejemplo son simples (cambiar en producción)
- El superusuario por defecto es `admin/admin123`

## 📞 Soporte

Si tienes problemas o preguntas, revisa:
1. Los logs del servidor Django
2. La documentación en `README.md`
3. Los endpoints de la API directamente en el navegador
