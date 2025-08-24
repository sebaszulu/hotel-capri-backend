"""
Vistas para la API REST del sistema de gestión de reservas del Hotel Capri.
"""

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from datetime import datetime, timedelta

from .models import (
    Usuario, Cliente, Servicio, Habitacion, Reserva, Pago,
    ReservaServicioHabitacion, ServicioConsumido, Dotacion, Accion
)
from .serializers import (
    UsuarioSerializer, ClienteSerializer, ServicioSerializer, HabitacionSerializer,
    ReservaSerializer, PagoSerializer, ReservaServicioHabitacionSerializer,
    ServicioConsumidoSerializer, DotacionSerializer, AccionSerializer,
    ClienteListSerializer, HabitacionListSerializer, ReservaListSerializer,
    ServicioListSerializer
)


class UsuarioViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Usuario."""
    
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['rol']
    search_fields = ['nombre', 'apellido', 'correo']
    ordering_fields = ['nombre', 'apellido', 'rol']
    ordering = ['nombre']
    
    def get_serializer_class(self):
        """Retornar serializer apropiado según la acción."""
        if self.action == 'list':
            return UsuarioSerializer
        return UsuarioSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Cliente."""
    
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['nombre', 'apellido']
    search_fields = ['nombre', 'apellido', 'correo', 'telefono']
    ordering_fields = ['nombre', 'apellido', 'correo']
    ordering = ['nombre']
    
    def get_serializer_class(self):
        """Retornar serializer apropiado según la acción."""
        if self.action == 'list':
            return ClienteListSerializer
        return ClienteSerializer
    
    @action(detail=False, methods=['get'])
    def buscar_por_correo(self, request):
        """Buscar cliente por correo electrónico."""
        correo = request.query_params.get('correo', '')
        if correo:
            clientes = Cliente.objects.filter(correo__icontains=correo)
            serializer = self.get_serializer(clientes, many=True)
            return Response(serializer.data)
        return Response({'error': 'Parámetro correo requerido'}, status=status.HTTP_400_BAD_REQUEST)


class ServicioViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Servicio."""
    
    queryset = Servicio.objects.all()
    serializer_class = ServicioSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['nombre_servicio']
    search_fields = ['nombre_servicio']
    ordering_fields = ['nombre_servicio', 'precio']
    ordering = ['nombre_servicio']
    
    def get_serializer_class(self):
        """Retornar serializer apropiado según la acción."""
        if self.action == 'list':
            return ServicioListSerializer
        return ServicioSerializer
    
    @action(detail=False, methods=['get'])
    def por_precio(self, request):
        """Filtrar servicios por rango de precio."""
        precio_min = request.query_params.get('precio_min', 0)
        precio_max = request.query_params.get('precio_max', 999999)
        
        try:
            servicios = Servicio.objects.filter(
                precio__gte=precio_min,
                precio__lte=precio_max
            )
            serializer = self.get_serializer(servicios, many=True)
            return Response(serializer.data)
        except ValueError:
            return Response(
                {'error': 'Valores de precio inválidos'}, 
                status=status.HTTP_400_BAD_REQUEST
            )


class HabitacionViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Habitacion."""
    
    queryset = Habitacion.objects.all()
    serializer_class = HabitacionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['tipo', 'estado']
    search_fields = ['tipo']
    ordering_fields = ['tipo', 'precio', 'estado']
    ordering = ['id_habitacion']
    
    def get_serializer_class(self):
        """Retornar serializer apropiado según la acción."""
        if self.action == 'list':
            return HabitacionListSerializer
        return HabitacionSerializer
    
    @action(detail=False, methods=['get'])
    def disponibles(self, request):
        """Obtener habitaciones disponibles."""
        habitaciones = Habitacion.objects.filter(estado='disponible')
        serializer = self.get_serializer(habitaciones, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def por_tipo(self, request):
        """Filtrar habitaciones por tipo."""
        tipo = request.query_params.get('tipo', '')
        if tipo:
            habitaciones = Habitacion.objects.filter(tipo=tipo)
            serializer = self.get_serializer(habitaciones, many=True)
            return Response(serializer.data)
        return Response({'error': 'Parámetro tipo requerido'}, status=status.HTTP_400_BAD_REQUEST)


class ReservaViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Reserva."""
    
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['estado', 'id_cliente', 'id_habitacion']
    search_fields = ['id_cliente__nombre', 'id_cliente__apellido']
    ordering_fields = ['fecha_inicio', 'fecha_fin', 'estado']
    ordering = ['-fecha_inicio']
    
    def get_serializer_class(self):
        """Retornar serializer apropiado según la acción."""
        if self.action == 'list':
            return ReservaListSerializer
        return ReservaSerializer
    
    @action(detail=False, methods=['get'])
    def activas(self, request):
        """Obtener reservas activas (confirmadas)."""
        reservas = Reserva.objects.filter(estado='confirmada')
        serializer = self.get_serializer(reservas, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def por_fecha(self, request):
        """Filtrar reservas por rango de fechas."""
        fecha_inicio = request.query_params.get('fecha_inicio', '')
        fecha_fin = request.query_params.get('fecha_fin', '')
        
        if fecha_inicio and fecha_fin:
            try:
                reservas = Reserva.objects.filter(
                    fecha_inicio__gte=fecha_inicio,
                    fecha_fin__lte=fecha_fin
                )
                serializer = self.get_serializer(reservas, many=True)
                return Response(serializer.data)
            except ValueError:
                return Response(
                    {'error': 'Formato de fecha inválido'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
        return Response(
            {'error': 'Parámetros fecha_inicio y fecha_fin requeridos'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    @action(detail=True, methods=['post'])
    def cancelar(self, request, pk=None):
        """Cancelar una reserva."""
        reserva = self.get_object()
        reserva.estado = 'cancelada'
        reserva.save()
        
        # Actualizar estado de la habitación
        habitacion = reserva.id_habitacion
        habitacion.estado = 'disponible'
        habitacion.save()
        
        serializer = self.get_serializer(reserva)
        return Response(serializer.data)


class PagoViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Pago."""
    
    queryset = Pago.objects.all()
    serializer_class = PagoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['metodo_pago', 'estado_pago', 'id_reserva']
    search_fields = ['id_reserva__id_reserva']
    ordering_fields = ['fecha_pago', 'monto', 'estado_pago']
    ordering = ['-fecha_pago']
    
    @action(detail=False, methods=['get'])
    def exitosos(self, request):
        """Obtener pagos exitosos."""
        pagos = Pago.objects.filter(estado_pago='exitoso')
        serializer = self.get_serializer(pagos, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def por_metodo(self, request):
        """Filtrar pagos por método de pago."""
        metodo = request.query_params.get('metodo', '')
        if metodo:
            pagos = Pago.objects.filter(metodo_pago=metodo)
            serializer = self.get_serializer(pagos, many=True)
            return Response(serializer.data)
        return Response({'error': 'Parámetro metodo requerido'}, status=status.HTTP_400_BAD_REQUEST)


class ReservaServicioHabitacionViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo ReservaServicioHabitacion."""
    
    queryset = ReservaServicioHabitacion.objects.all()
    serializer_class = ReservaServicioHabitacionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['id_reserva', 'id_habitacion', 'id_servicio']
    ordering_fields = ['id_reserva', 'id_habitacion']
    ordering = ['id_reserva']


class ServicioConsumidoViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo ServicioConsumido."""
    
    queryset = ServicioConsumido.objects.all()
    serializer_class = ServicioConsumidoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['id_servicio', 'reserva_servicio_habitacion_id_habitacion']
    ordering_fields = ['cantidad']
    ordering = ['-cantidad']


class DotacionViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Dotacion."""
    
    queryset = Dotacion.objects.all()
    serializer_class = DotacionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['tipo', 'id_habitacion']
    search_fields = ['nombre_dotacion', 'tipo']
    ordering_fields = ['nombre_dotacion', 'tipo']
    ordering = ['nombre_dotacion']
    
    @action(detail=False, methods=['get'])
    def por_habitacion(self, request):
        """Obtener dotaciones por habitación."""
        habitacion_id = request.query_params.get('habitacion_id', '')
        if habitacion_id:
            dotaciones = Dotacion.objects.filter(id_habitacion=habitacion_id)
            serializer = self.get_serializer(dotaciones, many=True)
            return Response(serializer.data)
        return Response({'error': 'Parámetro habitacion_id requerido'}, status=status.HTTP_400_BAD_REQUEST)


class AccionViewSet(viewsets.ModelViewSet):
    """ViewSet para el modelo Accion."""
    
    queryset = Accion.objects.all()
    serializer_class = AccionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['usuarios_id_usuario', 'accion']
    search_fields = ['accion']
    ordering_fields = ['fecha_hora', 'accion']
    ordering = ['-fecha_hora']
    
    @action(detail=False, methods=['get'])
    def recientes(self, request):
        """Obtener acciones recientes (últimas 24 horas)."""
        fecha_limite = datetime.now() - timedelta(hours=24)
        acciones = Accion.objects.filter(fecha_hora__gte=fecha_limite)
        serializer = self.get_serializer(acciones, many=True)
        return Response(serializer.data)
