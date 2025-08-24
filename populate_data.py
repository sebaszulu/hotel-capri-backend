#!/usr/bin/env python
"""
Script para poblar la base de datos con datos de ejemplo.
"""

import os
import django
from decimal import Decimal
from datetime import date, timedelta

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_capri.settings')
django.setup()

from reservas.models import (
    Usuario, Cliente, Servicio, Habitacion, Reserva, Pago,
    ReservaServicioHabitacion, ServicioConsumido, Dotacion, Accion
)

def create_sample_data():
    """Crear datos de ejemplo para el sistema."""
    
    print("Creando datos de ejemplo...")
    
    # Crear usuarios
    usuarios_data = [
        {'rol': 'admin', 'nombre': 'Juan', 'apellido': 'Administrador', 'correo': 'admin@hotelcapri.com', 'contrasena': 'admin123'},
        {'rol': 'recepcionista', 'nombre': 'María', 'apellido': 'Recepción', 'correo': 'recepcion@hotelcapri.com', 'contrasena': 'recepcion123'},
        {'rol': 'gerente', 'nombre': 'Carlos', 'apellido': 'Gerente', 'correo': 'gerente@hotelcapri.com', 'contrasena': 'gerente123'},
        {'rol': 'limpieza', 'nombre': 'Ana', 'apellido': 'Limpieza', 'correo': 'limpieza@hotelcapri.com', 'contrasena': 'limpieza123'},
    ]
    
    usuarios = []
    for data in usuarios_data:
        usuario, created = Usuario.objects.get_or_create(
            correo=data['correo'],
            defaults=data
        )
        usuarios.append(usuario)
        if created:
            print(f"Usuario creado: {usuario.nombre} {usuario.apellido}")
    
    # Crear clientes
    clientes_data = [
        {'nombre': 'Pedro', 'apellido': 'García', 'telefono': '3001234567', 'correo': 'pedro.garcia@email.com'},
        {'nombre': 'Laura', 'apellido': 'Martínez', 'telefono': '3002345678', 'correo': 'laura.martinez@email.com'},
        {'nombre': 'Roberto', 'apellido': 'López', 'telefono': '3003456789', 'correo': 'roberto.lopez@email.com'},
        {'nombre': 'Carmen', 'apellido': 'Rodríguez', 'telefono': '3004567890', 'correo': 'carmen.rodriguez@email.com'},
        {'nombre': 'Miguel', 'apellido': 'Fernández', 'telefono': '3005678901', 'correo': 'miguel.fernandez@email.com'},
    ]
    
    clientes = []
    for data in clientes_data:
        cliente, created = Cliente.objects.get_or_create(
            correo=data['correo'],
            defaults=data
        )
        clientes.append(cliente)
        if created:
            print(f"Cliente creado: {cliente.nombre} {cliente.apellido}")
    
    # Crear servicios
    servicios_data = [
        {'nombre_servicio': 'WiFi Premium', 'precio': Decimal('15.00')},
        {'nombre_servicio': 'Desayuno Buffet', 'precio': Decimal('25.00')},
        {'nombre_servicio': 'Limpieza Diaria', 'precio': Decimal('10.00')},
        {'nombre_servicio': 'Estacionamiento', 'precio': Decimal('20.00')},
        {'nombre_servicio': 'Servicio de Habitación', 'precio': Decimal('30.00')},
        {'nombre_servicio': 'Gimnasio', 'precio': Decimal('15.00')},
        {'nombre_servicio': 'Piscina', 'precio': Decimal('0.00')},
        {'nombre_servicio': 'Spa', 'precio': Decimal('50.00')},
    ]
    
    servicios = []
    for data in servicios_data:
        servicio, created = Servicio.objects.get_or_create(
            nombre_servicio=data['nombre_servicio'],
            defaults=data
        )
        servicios.append(servicio)
        if created:
            print(f"Servicio creado: {servicio.nombre_servicio} - ${servicio.precio}")
    
    # Crear habitaciones
    habitaciones_data = [
        {'tipo': 'estándar', 'precio': Decimal('80.00'), 'estado': 'disponible'},
        {'tipo': 'estándar', 'precio': Decimal('80.00'), 'estado': 'disponible'},
        {'tipo': 'estándar', 'precio': Decimal('80.00'), 'estado': 'disponible'},
        {'tipo': 'suite', 'precio': Decimal('150.00'), 'estado': 'disponible'},
        {'tipo': 'suite', 'precio': Decimal('150.00'), 'estado': 'disponible'},
        {'tipo': 'premium', 'precio': Decimal('200.00'), 'estado': 'disponible'},
        {'tipo': 'premium', 'precio': Decimal('200.00'), 'estado': 'disponible'},
        {'tipo': 'premium', 'precio': Decimal('200.00'), 'estado': 'disponible'},
    ]
    
    habitaciones = []
    for data in habitaciones_data:
        habitacion, created = Habitacion.objects.get_or_create(
            tipo=data['tipo'],
            precio=data['precio'],
            defaults=data
        )
        habitaciones.append(habitacion)
        if created:
            print(f"Habitación creada: {habitacion.tipo} - ${habitacion.precio}")
    
    # Crear reservas
    reservas_data = [
        {
            'fecha_inicio': date.today() + timedelta(days=1),
            'fecha_fin': date.today() + timedelta(days=3),
            'estado': 'confirmada',
            'id_cliente': clientes[0],
            'id_habitacion': habitaciones[0]
        },
        {
            'fecha_inicio': date.today() + timedelta(days=2),
            'fecha_fin': date.today() + timedelta(days=5),
            'estado': 'confirmada',
            'id_cliente': clientes[1],
            'id_habitacion': habitaciones[3]
        },
        {
            'fecha_inicio': date.today() + timedelta(days=7),
            'fecha_fin': date.today() + timedelta(days=10),
            'estado': 'confirmada',
            'id_cliente': clientes[2],
            'id_habitacion': habitaciones[5]
        },
    ]
    
    reservas = []
    for data in reservas_data:
        reserva, created = Reserva.objects.get_or_create(
            id_cliente=data['id_cliente'],
            id_habitacion=data['id_habitacion'],
            fecha_inicio=data['fecha_inicio'],
            defaults=data
        )
        reservas.append(reserva)
        if created:
            print(f"Reserva creada: {reserva.id_cliente} - Habitación {reserva.id_habitacion}")
            # Actualizar estado de la habitación
            habitacion = reserva.id_habitacion
            habitacion.estado = 'ocupada'
            habitacion.save()
    
    # Crear pagos
    for reserva in reservas:
        pago, created = Pago.objects.get_or_create(
            id_reserva=reserva,
            defaults={
                'monto': reserva.id_habitacion.precio * (reserva.fecha_fin - reserva.fecha_inicio).days,
                'metodo_pago': 'tarjeta',
                'estado_pago': 'exitoso',
                'id_reserva': reserva
            }
        )
        if created:
            print(f"Pago creado: ${pago.monto} para reserva {pago.id_reserva.id_reserva}")
    
    # Crear dotaciones
    dotaciones_data = [
        {'nombre_dotacion': 'Toallas', 'tipo': 'Baño', 'cantidad': '4', 'id_habitacion': habitaciones[0]},
        {'nombre_dotacion': 'Sábanas', 'tipo': 'Cama', 'cantidad': '2', 'id_habitacion': habitaciones[0]},
        {'nombre_dotacion': 'Almohadas', 'tipo': 'Cama', 'cantidad': '4', 'id_habitacion': habitaciones[0]},
        {'nombre_dotacion': 'TV', 'tipo': 'Entretenimiento', 'cantidad': '1', 'id_habitacion': habitaciones[0]},
        {'nombre_dotacion': 'Aire Acondicionado', 'tipo': 'Clima', 'cantidad': '1', 'id_habitacion': habitaciones[0]},
    ]
    
    for data in dotaciones_data:
        dotacion, created = Dotacion.objects.get_or_create(
            nombre_dotacion=data['nombre_dotacion'],
            id_habitacion=data['id_habitacion'],
            defaults=data
        )
        if created:
            print(f"Dotación creada: {dotacion.nombre_dotacion} para habitación {dotacion.id_habitacion.id_habitacion}")
    
    # Crear acciones de auditoría
    acciones_data = [
        {'accion': 'Sistema iniciado', 'id_usuario': 1, 'usuarios_id_usuario': usuarios[0]},
        {'accion': 'Datos de ejemplo cargados', 'id_usuario': 1, 'usuarios_id_usuario': usuarios[0]},
        {'accion': 'Reserva creada', 'id_usuario': 2, 'usuarios_id_usuario': usuarios[1]},
    ]
    
    for data in acciones_data:
        accion, created = Accion.objects.get_or_create(
            accion=data['accion'],
            usuarios_id_usuario=data['usuarios_id_usuario'],
            defaults=data
        )
        if created:
            print(f"Acción registrada: {accion.accion}")
    
    print("\n¡Datos de ejemplo creados exitosamente!")
    print(f"Total de registros creados:")
    print(f"- Usuarios: {Usuario.objects.count()}")
    print(f"- Clientes: {Cliente.objects.count()}")
    print(f"- Servicios: {Servicio.objects.count()}")
    print(f"- Habitaciones: {Habitacion.objects.count()}")
    print(f"- Reservas: {Reserva.objects.count()}")
    print(f"- Pagos: {Pago.objects.count()}")
    print(f"- Dotaciones: {Dotacion.objects.count()}")
    print(f"- Acciones: {Accion.objects.count()}")

if __name__ == '__main__':
    create_sample_data()

