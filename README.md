# Hotel Capri - Frontend React

Frontend en React para el sistema de gestión de reservas del Hotel Capri. Esta aplicación consume la API REST del backend Django.

## 🚀 Características

- **Dashboard interactivo** con estadísticas en tiempo real
- **Gestión completa de reservas** (crear, editar, cancelar, eliminar)
- **Interfaz moderna** con Material-UI
- **Diseño responsivo** para móviles y desktop
- **Navegación intuitiva** con sidebar y header
- **Integración completa** con la API del backend

## 🛠️ Tecnologías Utilizadas

- **React 18** - Biblioteca de interfaz de usuario
- **Vite** - Herramienta de construcción rápida
- **Material-UI** - Componentes de UI modernos
- **React Router** - Enrutamiento de la aplicación
- **Axios** - Cliente HTTP para la API
- **React Icons** - Iconos para la interfaz

## 📋 Prerrequisitos

- Node.js 18+ 
- npm o yarn
- Backend Django ejecutándose en `http://localhost:8000`

## 🚀 Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd capri_frontend
   ```

2. **Instalar dependencias**
   ```bash
   npm install
   ```

3. **Iniciar el servidor de desarrollo**
   ```bash
   npm run dev
   ```

4. **Abrir en el navegador**
   - La aplicación estará disponible en: `http://localhost:5173`

## 📁 Estructura del Proyecto

```
src/
├── components/          # Componentes reutilizables
│   ├── Layout/         # Componentes de layout
│   │   ├── Header.jsx
│   │   ├── Sidebar.jsx
│   │   └── Layout.jsx
│   ├── Reservas/       # Componentes específicos de reservas
│   ├── Habitaciones/   # Componentes específicos de habitaciones
│   ├── Clientes/       # Componentes específicos de clientes
│   └── Common/         # Componentes comunes
├── pages/              # Páginas principales
│   ├── Dashboard.jsx
│   ├── Reservas.jsx
│   ├── Habitaciones.jsx
│   ├── Clientes.jsx
│   └── Servicios.jsx
├── services/           # Servicios para la API
│   ├── api.js
│   ├── reservasService.js
│   ├── habitacionesService.js
│   ├── clientesService.js
│   └── serviciosService.js
├── hooks/              # Hooks personalizados
├── context/            # Contexto de React
├── utils/              # Utilidades
└── styles/             # Estilos
```

## 🔧 Configuración

### Variables de Entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
VITE_API_BASE_URL=http://localhost:8000/api
VITE_APP_TITLE=Hotel Capri - Sistema de Gestión
```

### Configuración de la API

La aplicación está configurada para conectarse al backend en `http://localhost:8000/api`. Si necesitas cambiar la URL, modifica el archivo `src/services/api.js`.

## 📱 Funcionalidades

### Dashboard
- Resumen de reservas activas
- Habitaciones disponibles
- Total de clientes
- Ingresos del día

### Gestión de Reservas
- Listar todas las reservas
- Crear nueva reserva
- Editar reserva existente
- Cancelar reserva
- Eliminar reserva
- Filtrar por estado

### Navegación
- Sidebar con menú completo
- Header con navegación rápida
- Diseño responsivo para móviles

## 🎨 Diseño

La aplicación utiliza Material-UI con un tema personalizado:

- **Colores principales**: Azul (#1976d2)
- **Colores secundarios**: Rojo (#dc004e)
- **Tipografía**: Roboto
- **Diseño**: Responsivo y moderno

## 🔌 Integración con el Backend

La aplicación se conecta automáticamente al backend Django a través de:

- **API Base**: `http://localhost:8000/api`
- **Endpoints principales**:
  - `/reservas/` - Gestión de reservas
  - `/habitaciones/` - Gestión de habitaciones
  - `/clientes/` - Gestión de clientes
  - `/servicios/` - Gestión de servicios

## 🚀 Scripts Disponibles

```bash
# Desarrollo
npm run dev          # Iniciar servidor de desarrollo
npm run build        # Construir para producción
npm run preview      # Vista previa de la build
npm run lint         # Ejecutar linter
```

## 🔒 Autenticación

La aplicación está preparada para autenticación. Los tokens se almacenan en localStorage y se envían automáticamente en las peticiones HTTP.

## 📊 Estado de Desarrollo

- ✅ **Dashboard** - Completado
- ✅ **Gestión de Reservas** - Completado
- ✅ **Gestión de Habitaciones** - Completado
- ✅ **Gestión de Clientes** - Completado
- ✅ **Gestión de Servicios** - Completado
- ✅ **Sistema de Autenticación** - Completado
- ✅ **Filtros Avanzados** - Completado
- ✅ **Sistema de Notificaciones** - Completado
- 🔄 **Gestión de Pagos** - En desarrollo
- 🔄 **Gráficos y Estadísticas** - En desarrollo

## 🤝 Contribución

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📄 Licencia

Este proyecto está bajo la licencia MIT.

## 📞 Soporte

Para soporte técnico o preguntas sobre el frontend, contacta al equipo de desarrollo.

## 🔗 Enlaces Relacionados

- [Backend Django](https://github.com/sebaszulu/hotel-capri-backend)
- [API Documentation](http://localhost:8000/api/)
- [Material-UI Documentation](https://mui.com/)
