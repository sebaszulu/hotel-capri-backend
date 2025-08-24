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

const Habitaciones = () => {
  const habitaciones = [
    { id: 1, numero: '101', tipo: 'Estándar', precio: 150000, capacidad: 2, estado: 'Disponible' },
    { id: 2, numero: '205', tipo: 'Suite', precio: 300000, capacidad: 4, estado: 'Ocupada' },
    { id: 3, numero: '302', tipo: 'Premium', precio: 250000, capacidad: 3, estado: 'Disponible' },
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
        Gestión de Habitaciones
      </Typography>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Número</TableCell>
              <TableCell>Tipo</TableCell>
              <TableCell>Precio/Noche</TableCell>
              <TableCell>Capacidad</TableCell>
              <TableCell>Estado</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {habitaciones.map((habitacion) => (
              <TableRow key={habitacion.id}>
                <TableCell>{habitacion.numero}</TableCell>
                <TableCell>{habitacion.tipo}</TableCell>
                <TableCell>${habitacion.precio.toLocaleString()}</TableCell>
                <TableCell>{habitacion.capacidad} personas</TableCell>
                <TableCell>{habitacion.estado}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};

export default Habitaciones;
