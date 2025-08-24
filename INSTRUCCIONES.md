# 🚀 Instrucciones Rápidas - Frontend React Hotel Capri

## Inicio Rápido

### 1. Navegar al directorio del frontend
```bash
cd capri_frontend
```

### 2. Instalar dependencias (si no están instaladas)
```bash
npm install
```

### 3. Iniciar el servidor de desarrollo
```bash
npm run dev
```

### 4. Abrir en el navegador
- **Frontend React**: http://localhost:5173
- **Backend Django**: http://localhost:8000/api/

## 🔧 Configuración

### Asegúrate de que el backend esté ejecutándose:
```bash
# En otra terminal, navegar al backend
cd capri_backend
source venv/bin/activate
python manage.py runserver
```

### Verificar que CORS esté configurado:
El backend ya tiene configurado CORS para permitir peticiones desde:
- http://localhost:5173
- http://127.0.0.1:5173

## 📱 Funcionalidades Disponibles

### ✅ Completadas:
- **Dashboard** - Estadísticas en tiempo real
- **Gestión de Reservas** - CRUD completo
- **Navegación** - Sidebar y header responsivos
- **Integración con API** - Conexión al backend

### 🔄 En Desarrollo:
- Gestión de Habitaciones
- Gestión de Clientes
- Gestión de Servicios
- Gestión de Pagos

## 🎯 Uso de la Aplicación

### Dashboard
- Muestra estadísticas del sistema
- Reservas activas, habitaciones disponibles, total de clientes

### Gestión de Reservas
- **Ver todas las reservas** en una tabla
- **Crear nueva reserva** con formulario
- **Editar reserva** existente
- **Cancelar reserva** (cambia estado a cancelada)
- **Eliminar reserva** (borra permanentemente)

### Navegación
- **Sidebar**: Menú completo con todas las secciones
- **Header**: Navegación rápida y menú de usuario
- **Responsive**: Funciona en móviles y desktop

## 🔌 Conexión con el Backend

La aplicación se conecta automáticamente a:
- **API Base**: http://localhost:8000/api
- **Endpoints principales**:
  - `/reservas/` - Gestión de reservas
  - `/habitaciones/` - Gestión de habitaciones
  - `/clientes/` - Gestión de clientes
  - `/servicios/` - Gestión de servicios

## 🛠️ Scripts Disponibles

```bash
# Desarrollo
npm run dev          # Iniciar servidor de desarrollo
npm run build        # Construir para producción
npm run preview      # Vista previa de la build
npm run lint         # Ejecutar linter
```

## 🎨 Tecnologías Utilizadas

- **React 18** - Biblioteca de UI
- **Vite** - Herramienta de construcción
- **Material-UI** - Componentes de UI
- **React Router** - Enrutamiento
- **Axios** - Cliente HTTP
- **React Icons** - Iconos

## 🔒 Autenticación

La aplicación está preparada para autenticación:
- Tokens se almacenan en localStorage
- Se envían automáticamente en peticiones HTTP
- Menú de usuario en el header

## 📊 Estado del Proyecto

### Frontend React:
- ✅ **Dashboard** - Completado
- ✅ **Gestión de Reservas** - Completado
- 🔄 **Otras páginas** - En desarrollo

### Backend Django:
- ✅ **API REST** - Completada
- ✅ **CORS** - Configurado
- ✅ **Base de datos** - Con datos de ejemplo

## 🚨 Solución de Problemas

### Error de CORS:
Si ves errores de CORS, asegúrate de que:
1. El backend esté ejecutándose en http://localhost:8000
2. CORS esté configurado correctamente
3. El frontend esté en http://localhost:5173

### Error de conexión a la API:
1. Verifica que el backend esté ejecutándose
2. Revisa la consola del navegador para errores
3. Verifica la URL de la API en `src/services/api.js`

### Error de dependencias:
```bash
# Reinstalar dependencias
rm -rf node_modules package-lock.json
npm install
```

## 📞 Soporte

Si tienes problemas:
1. Revisa la consola del navegador (F12)
2. Verifica que ambos servidores estén ejecutándose
3. Revisa los logs del backend
4. Consulta la documentación de Material-UI

## 🔗 Enlaces Útiles

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000/api/
- **Admin Django**: http://localhost:8000/admin/
- **Documentación Material-UI**: https://mui.com/
