import React, { useState } from 'react';
import {
  Box,
  Paper,
  Typography,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Grid,
  Chip,
  Collapse,
  IconButton
} from '@mui/material';
import {
  FilterList as FilterIcon,
  Clear as ClearIcon,
  ExpandMore as ExpandMoreIcon,
  ExpandLess as ExpandLessIcon
} from '@mui/icons-material';

const ReservaFilters = ({ onFilterChange, clientes, habitaciones }) => {
  const [expanded, setExpanded] = useState(false);
  const [filters, setFilters] = useState({
    fechaInicio: '',
    fechaFin: '',
    estado: '',
    cliente: '',
    habitacion: '',
    search: ''
  });

  const handleFilterChange = (field, value) => {
    const newFilters = { ...filters, [field]: value };
    setFilters(newFilters);
    onFilterChange(newFilters);
  };

  const handleClearFilters = () => {
    const clearedFilters = {
      fechaInicio: '',
      fechaFin: '',
      estado: '',
      cliente: '',
      habitacion: '',
      search: ''
    };
    setFilters(clearedFilters);
    onFilterChange(clearedFilters);
  };

  const hasActiveFilters = Object.values(filters).some(value => value !== '');

  return (
    <Paper sx={{ p: 2, mb: 2 }}>
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
        <Box display="flex" alignItems="center">
          <FilterIcon sx={{ mr: 1 }} />
          <Typography variant="h6">Filtros</Typography>
          {hasActiveFilters && (
            <Chip
              label="Activos"
              color="primary"
              size="small"
              sx={{ ml: 1 }}
            />
          )}
        </Box>
        <Box>
          <IconButton
            onClick={() => setExpanded(!expanded)}
            size="small"
          >
            {expanded ? <ExpandLessIcon /> : <ExpandMoreIcon />}
          </IconButton>
          {hasActiveFilters && (
            <IconButton
              onClick={handleClearFilters}
              size="small"
              color="error"
            >
              <ClearIcon />
            </IconButton>
          )}
        </Box>
      </Box>

      <Collapse in={expanded}>
        <Grid container spacing={2}>
          <Grid item xs={12} sm={6} md={3}>
            <TextField
              fullWidth
              label="Buscar"
              placeholder="Buscar por cliente o habitación..."
              value={filters.search}
              onChange={(e) => handleFilterChange('search', e.target.value)}
              size="small"
            />
          </Grid>
          
          <Grid item xs={12} sm={6} md={3}>
            <TextField
              fullWidth
              label="Fecha Inicio"
              type="date"
              value={filters.fechaInicio}
              onChange={(e) => handleFilterChange('fechaInicio', e.target.value)}
              InputLabelProps={{ shrink: true }}
              size="small"
            />
          </Grid>
          
          <Grid item xs={12} sm={6} md={3}>
            <TextField
              fullWidth
              label="Fecha Fin"
              type="date"
              value={filters.fechaFin}
              onChange={(e) => handleFilterChange('fechaFin', e.target.value)}
              InputLabelProps={{ shrink: true }}
              size="small"
            />
          </Grid>
          
          <Grid item xs={12} sm={6} md={3}>
            <FormControl fullWidth size="small">
              <InputLabel>Estado</InputLabel>
              <Select
                value={filters.estado}
                onChange={(e) => handleFilterChange('estado', e.target.value)}
                label="Estado"
              >
                <MenuItem value="">Todos</MenuItem>
                <MenuItem value="confirmada">Confirmada</MenuItem>
                <MenuItem value="cancelada">Cancelada</MenuItem>
                <MenuItem value="pendiente">Pendiente</MenuItem>
              </Select>
            </FormControl>
          </Grid>
          
          <Grid item xs={12} sm={6} md={3}>
            <FormControl fullWidth size="small">
              <InputLabel>Cliente</InputLabel>
              <Select
                value={filters.cliente}
                onChange={(e) => handleFilterChange('cliente', e.target.value)}
                label="Cliente"
              >
                <MenuItem value="">Todos</MenuItem>
                {clientes.map((cliente) => (
                  <MenuItem key={cliente.id_cliente} value={cliente.id_cliente}>
                    {cliente.nombre} {cliente.apellido}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>
          </Grid>
          
          <Grid item xs={12} sm={6} md={3}>
            <FormControl fullWidth size="small">
              <InputLabel>Habitación</InputLabel>
              <Select
                value={filters.habitacion}
                onChange={(e) => handleFilterChange('habitacion', e.target.value)}
                label="Habitación"
              >
                <MenuItem value="">Todas</MenuItem>
                {habitaciones.map((habitacion) => (
                  <MenuItem key={habitacion.id_habitacion} value={habitacion.id_habitacion}>
                    Habitación {habitacion.numero} - {habitacion.tipo}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>
          </Grid>
          
          <Grid item xs={12}>
            <Box display="flex" gap={1} flexWrap="wrap">
              {filters.search && (
                <Chip
                  label={`Buscar: ${filters.search}`}
                  onDelete={() => handleFilterChange('search', '')}
                  size="small"
                />
              )}
              {filters.fechaInicio && (
                <Chip
                  label={`Desde: ${filters.fechaInicio}`}
                  onDelete={() => handleFilterChange('fechaInicio', '')}
                  size="small"
                />
              )}
              {filters.fechaFin && (
                <Chip
                  label={`Hasta: ${filters.fechaFin}`}
                  onDelete={() => handleFilterChange('fechaFin', '')}
                  size="small"
                />
              )}
              {filters.estado && (
                <Chip
                  label={`Estado: ${filters.estado}`}
                  onDelete={() => handleFilterChange('estado', '')}
                  size="small"
                />
              )}
              {filters.cliente && (
                <Chip
                  label={`Cliente: ${clientes.find(c => c.id_cliente === filters.cliente)?.nombre || ''}`}
                  onDelete={() => handleFilterChange('cliente', '')}
                  size="small"
                />
              )}
              {filters.habitacion && (
                <Chip
                  label={`Habitación: ${habitaciones.find(h => h.id_habitacion === filters.habitacion)?.numero || ''}`}
                  onDelete={() => handleFilterChange('habitacion', '')}
                  size="small"
                />
              )}
            </Box>
          </Grid>
        </Grid>
      </Collapse>
    </Paper>
  );
};

export default ReservaFilters;

