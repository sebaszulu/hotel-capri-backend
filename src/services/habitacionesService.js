import api from './api';

// Servicio para manejar las habitaciones
export const habitacionesService = {
  // Obtener todas las habitaciones
  getAll: async (params = {}) => {
    try {
      const response = await api.get('/habitaciones/', { params });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Obtener una habitación específica
  getById: async (id) => {
    try {
      const response = await api.get(`/habitaciones/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Crear una nueva habitación
  create: async (habitacionData) => {
    try {
      const response = await api.post('/habitaciones/', habitacionData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Actualizar una habitación
  update: async (id, habitacionData) => {
    try {
      const response = await api.put(`/habitaciones/${id}/`, habitacionData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Eliminar una habitación
  delete: async (id) => {
    try {
      const response = await api.delete(`/habitaciones/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Obtener habitaciones disponibles
  getDisponibles: async () => {
    try {
      const response = await api.get('/habitaciones/disponibles/');
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Filtrar habitaciones por tipo
  getByTipo: async (tipo) => {
    try {
      const response = await api.get('/habitaciones/por_tipo/', {
        params: { tipo }
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Filtrar habitaciones por estado
  getByEstado: async (estado) => {
    try {
      const response = await api.get('/habitaciones/', {
        params: { estado }
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  }
};

