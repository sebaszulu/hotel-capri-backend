import api from './api';

// Servicio para manejar las reservas
export const reservasService = {
  // Obtener todas las reservas
  getAll: async (params = {}) => {
    try {
      const response = await api.get('/reservas/', { params });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Obtener una reserva específica
  getById: async (id) => {
    try {
      const response = await api.get(`/reservas/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Crear una nueva reserva
  create: async (reservaData) => {
    try {
      const response = await api.post('/reservas/', reservaData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Actualizar una reserva
  update: async (id, reservaData) => {
    try {
      const response = await api.put(`/reservas/${id}/`, reservaData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Eliminar una reserva
  delete: async (id) => {
    try {
      const response = await api.delete(`/reservas/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Obtener reservas activas
  getActivas: async () => {
    try {
      const response = await api.get('/reservas/activas/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Cancelar una reserva
  cancelar: async (id) => {
    try {
      const response = await api.post(`/reservas/${id}/cancelar/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Filtrar reservas por fecha
  getByDateRange: async (fechaInicio, fechaFin) => {
    try {
      const response = await api.get('/reservas/por_fecha/', {
        params: { fecha_inicio: fechaInicio, fecha_fin: fechaFin }
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  }
};
