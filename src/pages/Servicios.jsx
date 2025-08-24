import React from 'react';
import {
  Box,
  Typography,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow
} from '@mui/material';

const Servicios = () => {
  const servicios = [
    { id: 1, nombre: 'WiFi Premium', categoria: 'Hospedaje', precio: 50000, disponible: true },
    { id: 2, nombre: 'Desayuno Buffet', categoria: 'Alimentación', precio: 75000, disponible: true },
    { id: 3, nombre: 'Spa y Masajes', categoria: 'Bienestar', precio: 150000, disponible: true },
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
        Gestión de Servicios
      </Typography>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Nombre</TableCell>
              <TableCell>Categoría</TableCell>
              <TableCell>Precio</TableCell>
              <TableCell>Estado</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {servicios.map((servicio) => (
              <TableRow key={servicio.id}>
                <TableCell>{servicio.id}</TableCell>
                <TableCell>{servicio.nombre}</TableCell>
                <TableCell>{servicio.categoria}</TableCell>
                <TableCell>${servicio.precio.toLocaleString()}</TableCell>
                <TableCell>{servicio.disponible ? 'Disponible' : 'No disponible'}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};

export default Servicios;
