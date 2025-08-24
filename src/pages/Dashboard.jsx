import React from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Paper
} from '@mui/material';

const Dashboard = () => {
  return (
    <Box>
      <Typography variant="h4" gutterBottom sx={{ mb: 4 }}>
        Dashboard - Hotel Capri
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ backgroundColor: '#1976d2', color: 'white' }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Reservas Activas
              </Typography>
              <Typography variant="h4">
                5
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ backgroundColor: '#2e7d32', color: 'white' }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Habitaciones Disponibles
              </Typography>
              <Typography variant="h4">
                8
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ backgroundColor: '#ed6c02', color: 'white' }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Total Clientes
              </Typography>
              <Typography variant="h4">
                12
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card sx={{ backgroundColor: '#9c27b0', color: 'white' }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Ingresos Hoy
              </Typography>
              <Typography variant="h4">
                $2,500
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Bienvenido al Sistema de Gestión del Hotel Capri
            </Typography>
            <Typography variant="body1" color="textSecondary">
              El sistema está funcionando correctamente. Puedes gestionar reservas, habitaciones, clientes y servicios desde el menú lateral.
            </Typography>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;
