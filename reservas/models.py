"""
Modelos para el sistema de gestión de reservas del Hotel Capri.
Basados en el esquema SQL proporcionado.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal


class Usuario(models.Model):
    """Modelo para usuarios del sistema."""
    
    ROLES = [
        ('admin', 'Administrador'),
        ('recepcionista', 'Recepcionista'),
        ('gerente', 'Gerente'),
        ('limpieza', 'Limpieza'),
    ]
    
    id_usuario = models.AutoField(primary_key=True)
    rol = models.CharField(max_length=45, choices=ROLES, unique=True)
    nombre = models.CharField(max_length=45)
    apellido = models.CharField(max_length=45)
    correo = models.EmailField(max_length=70, unique=True)
    contrasena = models.CharField(max_length=100)
    
    class Meta:
        db_table = 'usuarios'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
    
    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.rol})"


class Cliente(models.Model):
    """Modelo para clientes del hotel."""
    
    id_cliente = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    correo = models.EmailField(max_length=50, unique=True)
    
    class Meta:
        db_table = 'clientes'
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Servicio(models.Model):
    """Modelo para servicios del hotel."""
    
    id_servicio = models.AutoField(primary_key=True)
    nombre_servicio = models.CharField(max_length=50)
    precio = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    
    class Meta:
        db_table = 'servicios'
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'
    
    def __str__(self):
        return f"{self.nombre_servicio} - ${self.precio}"


class Habitacion(models.Model):
    """Modelo para habitaciones del hotel."""
    
    TIPOS_HABITACION = [
        ('estándar', 'Estándar'),
        ('suite', 'Suite'),
        ('premium', 'Premium'),
    ]
    
    ESTADOS_HABITACION = [
        ('disponible', 'Disponible'),
        ('ocupada', 'Ocupada'),
        ('mantenimiento', 'Mantenimiento'),
    ]
    
    id_habitacion = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=20, choices=TIPOS_HABITACION)
    precio = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    estado = models.CharField(max_length=20, choices=ESTADOS_HABITACION, default='disponible')
    
    class Meta:
        db_table = 'habitaciones'
        verbose_name = 'Habitación'
        verbose_name_plural = 'Habitaciones'
    
    def __str__(self):
        return f"Habitación {self.id_habitacion} - {self.tipo} (${self.precio})"


class Reserva(models.Model):
    """Modelo para reservas del hotel."""
    
    ESTADOS_RESERVA = [
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
    ]
    
    id_reserva = models.AutoField(primary_key=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADOS_RESERVA, default='confirmada')
    id_cliente = models.ForeignKey(
        Cliente, 
        on_delete=models.CASCADE,
        db_column='id_cliente'
    )
    id_habitacion = models.ForeignKey(
        Habitacion, 
        on_delete=models.CASCADE,
        db_column='id_habitacion'
    )
    
    class Meta:
        db_table = 'reservas'
        verbose_name = 'Reserva'
        verbose_name_plural = 'Reservas'
    
    def __str__(self):
        return f"Reserva {self.id_reserva} - {self.id_cliente} ({self.fecha_inicio} a {self.fecha_fin})"
    
    def clean(self):
        from django.core.exceptions import ValidationError
        if self.fecha_inicio and self.fecha_fin:
            if self.fecha_inicio >= self.fecha_fin:
                raise ValidationError('La fecha de fin debe ser posterior a la fecha de inicio.')


class Pago(models.Model):
    """Modelo para pagos de reservas."""
    
    METODOS_PAGO = [
        ('tarjeta', 'Tarjeta'),
        ('efectivo', 'Efectivo'),
        ('transferencia', 'Transferencia'),
    ]
    
    ESTADOS_PAGO = [
        ('exitoso', 'Exitoso'),
        ('fallido', 'Fallido'),
    ]
    
    id_pago = models.AutoField(primary_key=True)
    monto = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    fecha_pago = models.DateTimeField(auto_now_add=True)
    metodo_pago = models.CharField(max_length=20, choices=METODOS_PAGO)
    estado_pago = models.CharField(max_length=20, choices=ESTADOS_PAGO, default='exitoso')
    id_reserva = models.ForeignKey(
        Reserva, 
        on_delete=models.CASCADE,
        db_column='id_reserva'
    )
    
    class Meta:
        db_table = 'pagos'
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'
    
    def __str__(self):
        return f"Pago {self.id_pago} - ${self.monto} ({self.metodo_pago})"


class ReservaServicioHabitacion(models.Model):
    """Modelo intermedio para relacionar reservas, servicios y habitaciones."""
    
    id_habitacion = models.OneToOneField(
        Habitacion, 
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='id_habitacion'
    )
    id_reserva = models.ForeignKey(
        Reserva, 
        on_delete=models.CASCADE,
        db_column='id_reserva'
    )
    id_servicio = models.ForeignKey(
        Servicio, 
        on_delete=models.CASCADE,
        db_column='id_servicio'
    )
    
    class Meta:
        db_table = 'reserva_servicio_habitacion'
        verbose_name = 'Reserva Servicio Habitación'
        verbose_name_plural = 'Reservas Servicios Habitaciones'
    
    def __str__(self):
        return f"Reserva {self.id_reserva} - Habitación {self.id_habitacion} - Servicio {self.id_servicio}"


class ServicioConsumido(models.Model):
    """Modelo para servicios consumidos por reserva."""
    
    id_servicio_consumido = models.AutoField(primary_key=True)
    id_servicio = models.ForeignKey(
        Servicio, 
        on_delete=models.CASCADE,
        db_column='id_servicio'
    )
    cantidad = models.IntegerField(validators=[MinValueValidator(1)])
    reserva_servicio_habitacion_id_habitacion = models.ForeignKey(
        ReservaServicioHabitacion, 
        on_delete=models.CASCADE,
        db_column='reserva_servicio_habitacion_id_habitacion'
    )
    
    class Meta:
        db_table = 'servicios_consumidos'
        verbose_name = 'Servicio Consumido'
        verbose_name_plural = 'Servicios Consumidos'
    
    def __str__(self):
        return f"{self.cantidad}x {self.id_servicio}"


class Dotacion(models.Model):
    """Modelo para dotaciones de las habitaciones."""
    
    id_dotacion = models.AutoField(primary_key=True)
    nombre_dotacion = models.CharField(max_length=45)
    tipo = models.CharField(max_length=45)
    cantidad = models.CharField(max_length=45)
    id_habitacion = models.ForeignKey(
        Habitacion, 
        on_delete=models.CASCADE,
        db_column='id_habitacion'
    )
    
    class Meta:
        db_table = 'dotaciones'
        verbose_name = 'Dotación'
        verbose_name_plural = 'Dotaciones'
    
    def __str__(self):
        return f"{self.nombre_dotacion} ({self.cantidad}) - {self.tipo}"


class Accion(models.Model):
    """Modelo para auditoría de acciones del sistema."""
    
    id_auditoria = models.AutoField(primary_key=True)
    accion = models.CharField(max_length=255)
    fecha_hora = models.DateTimeField(auto_now_add=True)
    id_usuario = models.IntegerField()
    usuarios_id_usuario = models.ForeignKey(
        Usuario, 
        on_delete=models.CASCADE,
        db_column='usuarios_id_usuario'
    )
    
    class Meta:
        db_table = 'acciones'
        verbose_name = 'Acción'
        verbose_name_plural = 'Acciones'
    
    def __str__(self):
        return f"{self.accion} - {self.usuarios_id_usuario} ({self.fecha_hora})"
