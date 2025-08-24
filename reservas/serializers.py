"""
Serializers para la API REST del sistema de gestión de reservas del Hotel Capri.
"""

from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import (
    Usuario, Cliente, Servicio, Habitacion, Reserva, Pago,
    ReservaServicioHabitacion, ServicioConsumido, Dotacion, Accion
)


class UsuarioSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Usuario."""
    
    class Meta:
        model = Usuario
        fields = [
            'id_usuario', 'rol', 'nombre', 'apellido', 
            'correo', 'contrasena'
        ]
        extra_kwargs = {
            'contrasena': {'write_only': True},
            'correo': {'required': True},
        }
    
    def validate_correo(self, value):
        """Validar formato de correo electrónico."""
        if not value or '@' not in value:
            raise serializers.ValidationError("El correo electrónico debe ser válido.")
        return value


class ClienteSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Cliente."""
    
    class Meta:
        model = Cliente
        fields = ['id_cliente', 'nombre', 'apellido', 'telefono', 'correo']
        extra_kwargs = {
            'correo': {'required': True},
            'telefono': {'required': False},
        }
    
    def validate_correo(self, value):
        """Validar formato de correo electrónico."""
        if not value or '@' not in value:
            raise serializers.ValidationError("El correo electrónico debe ser válido.")
        return value


class ServicioSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Servicio."""
    
    class Meta:
        model = Servicio
        fields = ['id_servicio', 'nombre_servicio', 'precio']
    
    def validate_precio(self, value):
        """Validar que el precio sea positivo."""
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a cero.")
        return value


class HabitacionSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Habitacion."""
    
    class Meta:
        model = Habitacion
        fields = ['id_habitacion', 'tipo', 'precio', 'estado']
    
    def validate_precio(self, value):
        """Validar que el precio sea positivo."""
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a cero.")
        return value


class ReservaSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Reserva."""
    
    cliente_nombre = serializers.CharField(source='id_cliente.nombre', read_only=True)
    cliente_apellido = serializers.CharField(source='id_cliente.apellido', read_only=True)
    habitacion_numero = serializers.IntegerField(source='id_habitacion.id_habitacion', read_only=True)
    habitacion_tipo = serializers.CharField(source='id_habitacion.tipo', read_only=True)
    
    class Meta:
        model = Reserva
        fields = [
            'id_reserva', 'fecha_inicio', 'fecha_fin', 'estado',
            'id_cliente', 'id_habitacion', 'cliente_nombre', 
            'cliente_apellido', 'habitacion_numero', 'habitacion_tipo'
        ]
    
    def validate(self, data):
        """Validar fechas de la reserva."""
        fecha_inicio = data.get('fecha_inicio')
        fecha_fin = data.get('fecha_fin')
        
        if fecha_inicio and fecha_fin:
            if fecha_inicio >= fecha_fin:
                raise serializers.ValidationError(
                    "La fecha de fin debe ser posterior a la fecha de inicio."
                )
        
        return data


class PagoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Pago."""
    
    reserva_info = serializers.CharField(source='id_reserva.id_reserva', read_only=True)
    
    class Meta:
        model = Pago
        fields = [
            'id_pago', 'monto', 'fecha_pago', 'metodo_pago',
            'estado_pago', 'id_reserva', 'reserva_info'
        ]
        read_only_fields = ['fecha_pago']
    
    def validate_monto(self, value):
        """Validar que el monto sea positivo."""
        if value <= 0:
            raise serializers.ValidationError("El monto debe ser mayor a cero.")
        return value


class ReservaServicioHabitacionSerializer(serializers.ModelSerializer):
    """Serializer para el modelo ReservaServicioHabitacion."""
    
    habitacion_info = serializers.CharField(source='id_habitacion.id_habitacion', read_only=True)
    reserva_info = serializers.CharField(source='id_reserva.id_reserva', read_only=True)
    servicio_info = serializers.CharField(source='id_servicio.nombre_servicio', read_only=True)
    
    class Meta:
        model = ReservaServicioHabitacion
        fields = [
            'id_habitacion', 'id_reserva', 'id_servicio',
            'habitacion_info', 'reserva_info', 'servicio_info'
        ]


class ServicioConsumidoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo ServicioConsumido."""
    
    servicio_nombre = serializers.CharField(source='id_servicio.nombre_servicio', read_only=True)
    servicio_precio = serializers.DecimalField(
        source='id_servicio.precio', 
        max_digits=10, 
        decimal_places=2, 
        read_only=True
    )
    
    class Meta:
        model = ServicioConsumido
        fields = [
            'id_servicio_consumido', 'id_servicio', 'cantidad',
            'reserva_servicio_habitacion_id_habitacion',
            'servicio_nombre', 'servicio_precio'
        ]
    
    def validate_cantidad(self, value):
        """Validar que la cantidad sea positiva."""
        if value <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor a cero.")
        return value


class DotacionSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Dotacion."""
    
    habitacion_numero = serializers.IntegerField(source='id_habitacion.id_habitacion', read_only=True)
    
    class Meta:
        model = Dotacion
        fields = [
            'id_dotacion', 'nombre_dotacion', 'tipo', 'cantidad',
            'id_habitacion', 'habitacion_numero'
        ]


class AccionSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Accion."""
    
    usuario_nombre = serializers.CharField(source='usuarios_id_usuario.nombre', read_only=True)
    usuario_apellido = serializers.CharField(source='usuarios_id_usuario.apellido', read_only=True)
    
    class Meta:
        model = Accion
        fields = [
            'id_auditoria', 'accion', 'fecha_hora', 'id_usuario',
            'usuarios_id_usuario', 'usuario_nombre', 'usuario_apellido'
        ]
        read_only_fields = ['fecha_hora']


# Serializers para listas con información resumida
class ClienteListSerializer(serializers.ModelSerializer):
    """Serializer para listar clientes con información resumida."""
    
    class Meta:
        model = Cliente
        fields = ['id_cliente', 'nombre', 'apellido', 'correo']


class HabitacionListSerializer(serializers.ModelSerializer):
    """Serializer para listar habitaciones con información resumida."""
    
    class Meta:
        model = Habitacion
        fields = ['id_habitacion', 'tipo', 'precio', 'estado']


class ReservaListSerializer(serializers.ModelSerializer):
    """Serializer para listar reservas con información resumida."""
    
    cliente = serializers.CharField(source='id_cliente.nombre', read_only=True)
    habitacion = serializers.IntegerField(source='id_habitacion.id_habitacion', read_only=True)
    
    class Meta:
        model = Reserva
        fields = ['id_reserva', 'fecha_inicio', 'fecha_fin', 'estado', 'cliente', 'habitacion']


class ServicioListSerializer(serializers.ModelSerializer):
    """Serializer para listar servicios con información resumida."""
    
    class Meta:
        model = Servicio
        fields = ['id_servicio', 'nombre_servicio', 'precio']


# Serializers para autenticación
class LoginSerializer(serializers.Serializer):
    """Serializer para el login de usuarios."""
    
    correo = serializers.EmailField()
    contrasena = serializers.CharField(write_only=True)
    
    def validate(self, data):
        """Validar credenciales del usuario."""
        correo = data.get('correo')
        contrasena = data.get('contrasena')
        
        if correo and contrasena:
            # Buscar usuario por correo
            try:
                usuario = Usuario.objects.get(correo=correo)
                # Verificar contraseña (asumiendo que está hasheada)
                if usuario.contrasena == contrasena:  # En producción usar check_password
                    data['usuario'] = usuario
                    return data
                else:
                    raise serializers.ValidationError("Credenciales inválidas.")
            except Usuario.DoesNotExist:
                raise serializers.ValidationError("Credenciales inválidas.")
        else:
            raise serializers.ValidationError("Debe proporcionar correo y contraseña.")
        
        return data


class RegisterSerializer(serializers.ModelSerializer):
    """Serializer para el registro de usuarios."""
    
    contrasena_confirmacion = serializers.CharField(write_only=True)
    
    class Meta:
        model = Usuario
        fields = ['rol', 'nombre', 'apellido', 'correo', 'contrasena', 'contrasena_confirmacion']
        extra_kwargs = {
            'contrasena': {'write_only': True},
        }
    
    def validate(self, data):
        """Validar datos del registro."""
        if data['contrasena'] != data['contrasena_confirmacion']:
            raise serializers.ValidationError("Las contraseñas no coinciden.")
        
        # Verificar que el correo no esté en uso
        if Usuario.objects.filter(correo=data['correo']).exists():
            raise serializers.ValidationError("El correo electrónico ya está en uso.")
        
        return data
    
    def create(self, validated_data):
        """Crear nuevo usuario."""
        validated_data.pop('contrasena_confirmacion')
        # En producción, hashear la contraseña aquí
        return Usuario.objects.create(**validated_data)


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer para el perfil del usuario."""
    
    class Meta:
        model = Usuario
        fields = ['id_usuario', 'rol', 'nombre', 'apellido', 'correo']
        read_only_fields = ['id_usuario']

