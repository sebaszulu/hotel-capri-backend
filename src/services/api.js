import axios from 'axios';

// Configuración de la API del backend
const API_BASE_URL = 'http://localhost:8000/api';

// Crear instancia de axios con configuración base
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000, // 10 segundos de timeout
});

// Interceptor para manejar errores de la API
api.interceptors.response.use(
  (response) => {
    // Si la respuesta es exitosa, la devolvemos tal como está
    return response;
  },
  (error) => {
    // Manejo de errores
    console.error('API Error:', error);
    
    if (error.response) {
      // El servidor respondió con un código de estado fuera del rango 2xx
      console.error('Error Response:', error.response.data);
      console.error('Status:', error.response.status);
    } else if (error.request) {
      // La petición fue hecha pero no se recibió respuesta
      console.error('No response received:', error.request);
    } else {
      // Algo pasó al configurar la petición
      console.error('Request setup error:', error.message);
    }
    
    return Promise.reject(error);
  }
);

// Interceptor para agregar headers de autenticación si es necesario
api.interceptors.request.use(
  (config) => {
    // Aquí puedes agregar tokens de autenticación si los necesitas
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
