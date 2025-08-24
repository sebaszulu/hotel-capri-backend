import api from './api';

// Servicio para manejar los servicios
export const serviciosService = {
  // Obtener todos los servicios
  getAll: async (params = {}) => {
    try {
      const response = await api.get('/servicios/', { params });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Obtener un servicio específico
  getById: async (id) => {
    try {
      const response = await api.get(`/servicios/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Crear un nuevo servicio
  create: async (servicioData) => {
    try {
      const response = await api.post('/servicios/', servicioData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Actualizar un servicio
  update: async (id, servicioData) => {
    try {
      const response = await api.put(`/servicios/${id}/`, servicioData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Eliminar un servicio
  delete: async (id) => {
    try {
      const response = await api.delete(`/servicios/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Filtrar servicios por rango de precio
  getByPrecio: async (precioMin, precioMax) => {
    try {
      const response = await api.get('/servicios/por_precio/', {
        params: { precio_min: precioMin, precio_max: precioMax }
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  }
};

