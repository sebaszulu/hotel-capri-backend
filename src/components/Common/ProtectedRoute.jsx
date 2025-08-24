import React from 'react';

const ProtectedRoute = ({ children }) => {
  // Por ahora, permitir acceso directo sin autenticación
  return children;
};

export default ProtectedRoute;
