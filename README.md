# Sistema de Gestión de Reservas - Hotel Capri

API REST completa para el sistema de gestión de reservas del Hotel Capri, desarrollada con Django Rest Framework.

## 🏗️ Características

- **CRUD completo** para todos los modelos del sistema
- **API REST** con Django Rest Framework
- **Autenticación** y permisos configurados
- **Filtros y búsqueda** avanzada
- **Validaciones** de datos
- **Panel de administración** personalizado
- **Documentación automática** de la API
- **Base de datos MySQL** compatible

## 📋 Modelos del Sistema

- **Usuarios**: Gestión de usuarios del sistema (admin, recepcionista, gerente, limpieza)
- **Clientes**: Información de clientes del hotel
- **Habitaciones**: Gestión de habitaciones (estándar, suite, premium)
- **Reservas**: Sistema de reservas con fechas y estados
- **Servicios**: Servicios adicionales del hotel
- **Pagos**: Gestión de pagos con diferentes métodos
- **Dotaciones**: Equipamiento de las habitaciones
- **Auditoría**: Registro de acciones del sistema

## 🚀 Instalación

### Prerrequisitos

- Python 3.8+
- MySQL 8.0+
- pip

### Pasos de instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd capri_backend
   ```

2. **Crear entorno virtual**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # En Linux/Mac
   # o
   venv\Scripts\activate  # En Windows
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar base de datos**
   
   Crear la base de datos MySQL:
   ```sql
   CREATE DATABASE hotel_capri24 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

5. **Configurar variables de entorno**
   
   Crear un archivo `.env` en la raíz del proyecto:
   ```env
   DB_NAME=hotel_capri24
   DB_USER=tu_usuario
   DB_PASSWORD=tu_contraseña
   DB_HOST=localhost
   DB_PORT=3306
   SECRET_KEY=tu_clave_secreta
   DEBUG=True
   ```

6. **Ejecutar migraciones**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Crear superusuario**
   ```bash
   python manage.py createsuperuser
   ```

8. **Ejecutar el servidor**
   ```bash
   python manage.py runserver
   ```

## 📚 Uso de la API

### Endpoints principales

- **Usuarios**: `/api/usuarios/`
- **Clientes**: `/api/clientes/`
- **Habitaciones**: `/api/habitaciones/`
- **Reservas**: `/api/reservas/`
- **Servicios**: `/api/servicios/`
- **Pagos**: `/api/pagos/`
- **Dotaciones**: `/api/dotaciones/`

### Ejemplos de uso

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

#### Obtener habitaciones disponibles
```bash
curl http://localhost:8000/api/habitaciones/disponibles/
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

### Filtros disponibles

- **Búsqueda**: `?search=texto`
- **Filtros**: `?estado=confirmada&tipo=suite`
- **Ordenamiento**: `?ordering=-fecha_inicio`
- **Paginación**: `?page=2`

## 🔧 Funcionalidades Especiales

### Habitaciones
- `GET /api/habitaciones/disponibles/` - Habitaciones disponibles
- `GET /api/habitaciones/por_tipo/?tipo=suite` - Filtrar por tipo

### Reservas
- `GET /api/reservas/activas/` - Reservas confirmadas
- `POST /api/reservas/{id}/cancelar/` - Cancelar reserva
- `GET /api/reservas/por_fecha/?fecha_inicio=2025-01-01&fecha_fin=2025-01-31` - Por rango de fechas

### Clientes
- `GET /api/clientes/buscar_por_correo/?correo=email@example.com` - Búsqueda por correo

### Servicios
- `GET /api/servicios/por_precio/?precio_min=50&precio_max=200` - Por rango de precio

### Pagos
- `GET /api/pagos/exitosos/` - Pagos exitosos
- `GET /api/pagos/por_metodo/?metodo=tarjeta` - Por método de pago

## 🛠️ Panel de Administración

Accede al panel de administración en: `http://localhost:8000/admin/`

Características del admin:
- Gestión completa de todos los modelos
- Filtros y búsquedas avanzadas
- Acciones en lote (confirmar/cancelar reservas, marcar pagos, etc.)
- Interfaz personalizada para el Hotel Capri

## 📖 Documentación de la API

La documentación automática está disponible en: `http://localhost:8000/docs/`

## 🧪 Pruebas

Para ejecutar las pruebas:
```bash
python manage.py test
```

## 📁 Estructura del Proyecto

```
capri_backend/
├── hotel_capri/          # Configuración principal del proyecto
├── reservas/             # Aplicación principal
│   ├── models.py         # Modelos de datos
│   ├── serializers.py    # Serializers para la API
│   ├── views.py          # Vistas y ViewSets
│   ├── urls.py           # URLs de la aplicación
│   └── admin.py          # Configuración del admin
├── manage.py             # Script de gestión de Django
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Este archivo
```

## 🔒 Seguridad

- Autenticación configurada
- Permisos por defecto: lectura para todos, escritura para autenticados
- Validaciones de datos en modelos y serializers
- Protección CSRF habilitada

## 🚀 Despliegue

Para producción, considera:
- Cambiar `DEBUG=False`
- Configurar `ALLOWED_HOSTS`
- Usar variables de entorno para credenciales
- Configurar un servidor web (nginx + gunicorn)
- Configurar SSL/TLS

## 📞 Soporte

Para soporte técnico o preguntas sobre el sistema, contacta al equipo de desarrollo.

## 📄 Licencia

Este proyecto está bajo la licencia MIT.
