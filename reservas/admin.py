"""
Configuración del panel de administración para el sistema de gestión de reservas del Hotel Capri.
"""

from django.contrib import admin
from .models import (
    Usuario, Cliente, Servicio, Habitacion, Reserva, Pago,
    ReservaServicioHabitacion, ServicioConsumido, Dotacion, Accion
)


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    """Administración de usuarios."""
    
    list_display = ['id_usuario', 'nombre', 'apellido', 'rol', 'correo']
    list_filter = ['rol']
    search_fields = ['nombre', 'apellido', 'correo']
    ordering = ['nombre', 'apellido']
    readonly_fields = ['id_usuario']


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    """Administración de clientes."""
    
    list_display = ['id_cliente', 'nombre', 'apellido', 'correo', 'telefono']
    list_filter = ['nombre', 'apellido']
    search_fields = ['nombre', 'apellido', 'correo', 'telefono']
    ordering = ['nombre', 'apellido']
    readonly_fields = ['id_cliente']


@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    """Administración de servicios."""
    
    list_display = ['id_servicio', 'nombre_servicio', 'precio']
    list_filter = ['nombre_servicio']
    search_fields = ['nombre_servicio']
    ordering = ['nombre_servicio']
    readonly_fields = ['id_servicio']


@admin.register(Habitacion)
class HabitacionAdmin(admin.ModelAdmin):
    """Administración de habitaciones."""
    
    list_display = ['id_habitacion', 'tipo', 'precio', 'estado']
    list_filter = ['tipo', 'estado']
    search_fields = ['tipo']
    ordering = ['id_habitacion']
    readonly_fields = ['id_habitacion']
    
    actions = ['marcar_disponible', 'marcar_mantenimiento']
    
    def marcar_disponible(self, request, queryset):
        """Marcar habitaciones como disponibles."""
        updated = queryset.update(estado='disponible')
        self.message_user(request, f'{updated} habitación(es) marcada(s) como disponible(s).')
    marcar_disponible.short_description = "Marcar como disponible"
    
    def marcar_mantenimiento(self, request, queryset):
        """Marcar habitaciones en mantenimiento."""
        updated = queryset.update(estado='mantenimiento')
        self.message_user(request, f'{updated} habitación(es) marcada(s) en mantenimiento.')
    marcar_mantenimiento.short_description = "Marcar en mantenimiento"


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    """Administración de reservas."""
    
    list_display = [
        'id_reserva', 'id_cliente', 'id_habitacion', 
        'fecha_inicio', 'fecha_fin', 'estado'
    ]
    list_filter = ['estado', 'fecha_inicio', 'fecha_fin']
    search_fields = ['id_cliente__nombre', 'id_cliente__apellido']
    ordering = ['-fecha_inicio']
    readonly_fields = ['id_reserva']
    date_hierarchy = 'fecha_inicio'
    
    actions = ['confirmar_reservas', 'cancelar_reservas']
    
    def confirmar_reservas(self, request, queryset):
        """Confirmar reservas seleccionadas."""
        updated = queryset.update(estado='confirmada')
        self.message_user(request, f'{updated} reserva(s) confirmada(s).')
    confirmar_reservas.short_description = "Confirmar reservas"
    
    def cancelar_reservas(self, request, queryset):
        """Cancelar reservas seleccionadas."""
        updated = queryset.update(estado='cancelada')
        self.message_user(request, f'{updated} reserva(s) cancelada(s).')
    cancelar_reservas.short_description = "Cancelar reservas"


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    """Administración de pagos."""
    
    list_display = [
        'id_pago', 'id_reserva', 'monto', 'metodo_pago', 
        'estado_pago', 'fecha_pago'
    ]
    list_filter = ['metodo_pago', 'estado_pago', 'fecha_pago']
    search_fields = ['id_reserva__id_reserva']
    ordering = ['-fecha_pago']
    readonly_fields = ['id_pago', 'fecha_pago']
    date_hierarchy = 'fecha_pago'
    
    actions = ['marcar_exitoso', 'marcar_fallido']
    
    def marcar_exitoso(self, request, queryset):
        """Marcar pagos como exitosos."""
        updated = queryset.update(estado_pago='exitoso')
        self.message_user(request, f'{updated} pago(s) marcado(s) como exitoso(s).')
    marcar_exitoso.short_description = "Marcar como exitoso"
    
    def marcar_fallido(self, request, queryset):
        """Marcar pagos como fallidos."""
        updated = queryset.update(estado_pago='fallido')
        self.message_user(request, f'{updated} pago(s) marcado(s) como fallido(s).')
    marcar_fallido.short_description = "Marcar como fallido"


@admin.register(ReservaServicioHabitacion)
class ReservaServicioHabitacionAdmin(admin.ModelAdmin):
    """Administración de reserva servicio habitación."""
    
    list_display = ['id_habitacion', 'id_reserva', 'id_servicio']
    list_filter = ['id_servicio']
    search_fields = ['id_reserva__id_reserva', 'id_habitacion__id_habitacion']
    ordering = ['id_reserva']


@admin.register(ServicioConsumido)
class ServicioConsumidoAdmin(admin.ModelAdmin):
    """Administración de servicios consumidos."""
    
    list_display = [
        'id_servicio_consumido', 'id_servicio', 'cantidad',
        'reserva_servicio_habitacion_id_habitacion'
    ]
    list_filter = ['id_servicio']
    search_fields = ['id_servicio__nombre_servicio']
    ordering = ['-cantidad']
    readonly_fields = ['id_servicio_consumido']


@admin.register(Dotacion)
class DotacionAdmin(admin.ModelAdmin):
    """Administración de dotaciones."""
    
    list_display = [
        'id_dotacion', 'nombre_dotacion', 'tipo', 
        'cantidad', 'id_habitacion'
    ]
    list_filter = ['tipo', 'id_habitacion']
    search_fields = ['nombre_dotacion', 'tipo']
    ordering = ['nombre_dotacion']
    readonly_fields = ['id_dotacion']


@admin.register(Accion)
class AccionAdmin(admin.ModelAdmin):
    """Administración de acciones de auditoría."""
    
    list_display = [
        'id_auditoria', 'accion', 'usuarios_id_usuario', 
        'fecha_hora'
    ]
    list_filter = ['accion', 'fecha_hora', 'usuarios_id_usuario']
    search_fields = ['accion', 'usuarios_id_usuario__nombre']
    ordering = ['-fecha_hora']
    readonly_fields = ['id_auditoria', 'fecha_hora']
    date_hierarchy = 'fecha_hora'


# Configuración del sitio de administración
admin.site.site_header = "Hotel Capri - Administración"
admin.site.site_title = "Hotel Capri Admin"
admin.site.index_title = "Bienvenido al sistema de gestión del Hotel Capri"
