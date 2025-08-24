"""
URLs para la API REST del sistema de gestión de reservas del Hotel Capri.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

# Crear router para los ViewSets
router = DefaultRouter()
router.register(r'usuarios', views.UsuarioViewSet)
router.register(r'clientes', views.ClienteViewSet)
router.register(r'servicios', views.ServicioViewSet)
router.register(r'habitaciones', views.HabitacionViewSet)
router.register(r'reservas', views.ReservaViewSet)
router.register(r'pagos', views.PagoViewSet)
router.register(r'reserva-servicio-habitacion', views.ReservaServicioHabitacionViewSet)
router.register(r'servicios-consumidos', views.ServicioConsumidoViewSet)
router.register(r'dotaciones', views.DotacionViewSet)
router.register(r'acciones', views.AccionViewSet)

app_name = 'reservas'

urlpatterns = [
    # Incluir todas las rutas del router
    path('api/', include(router.urls)),
    
    # Rutas de autenticación
    path('api/auth/login/', views.LoginView.as_view(), name='login'),
    path('api/auth/register/', views.RegisterView.as_view(), name='register'),
    path('api/auth/logout/', views.LogoutView.as_view(), name='logout'),
    path('api/auth/profile/', views.UserProfileView.as_view(), name='profile'),
    path('api/auth/refresh/', views.RefreshTokenView.as_view(), name='refresh'),
    
    # Rutas adicionales específicas si las necesitas
    path('api/auth/', include('rest_framework.urls')),
]

