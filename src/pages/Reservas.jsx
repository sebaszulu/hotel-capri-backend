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

const Reservas = () => {
  const reservas = [
    { id: 1, cliente: 'Juan Pérez', habitacion: '101', fechaInicio: '2025-01-15', fechaFin: '2025-01-20', estado: 'Confirmada' },
    { id: 2, cliente: 'María García', habitacion: '205', fechaInicio: '2025-01-18', fechaFin: '2025-01-25', estado: 'Confirmada' },
    { id: 3, cliente: 'Carlos López', habitacion: '302', fechaInicio: '2025-01-20', fechaFin: '2025-01-22', estado: 'Cancelada' },
  ];

  return (
    <Box>
      <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
        Gestión de Reservas
      </Typography>

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Cliente</TableCell>
              <TableCell>Habitación</TableCell>
              <TableCell>Fecha Inicio</TableCell>
              <TableCell>Fecha Fin</TableCell>
              <TableCell>Estado</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {reservas.map((reserva) => (
              <TableRow key={reserva.id}>
                <TableCell>{reserva.id}</TableCell>
                <TableCell>{reserva.cliente}</TableCell>
                <TableCell>{reserva.habitacion}</TableCell>
                <TableCell>{reserva.fechaInicio}</TableCell>
                <TableCell>{reserva.fechaFin}</TableCell>
                <TableCell>{reserva.estado}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};

export default Reservas;
