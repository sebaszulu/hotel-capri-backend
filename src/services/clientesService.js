import api from './api';

// Servicio para manejar los clientes
export const clientesService = {
  // Obtener todos los clientes
  getAll: async (params = {}) => {
    try {
      const response = await api.get('/clientes/', { params });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Obtener un cliente específico
  getById: async (id) => {
    try {
      const response = await api.get(`/clientes/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Crear un nuevo cliente
  create: async (clienteData) => {
    try {
      const response = await api.post('/clientes/', clienteData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Actualizar un cliente
  update: async (id, clienteData) => {
    try {
      const response = await api.put(`/clientes/${id}/`, clienteData);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Eliminar un cliente
  delete: async (id) => {
    try {
      const response = await api.delete(`/clientes/${id}/`);
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Buscar clientes por correo
  buscarPorCorreo: async (correo) => {
    try {
      const response = await api.get('/clientes/buscar_por_correo/', {
        params: { correo }
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  },

  // Buscar clientes por nombre
  buscarPorNombre: async (nombre) => {
    try {
      const response = await api.get('/clientes/', {
        params: { search: nombre }
      });
      return response.data;
    } catch (error) {
      throw error;
    }
  }
};

