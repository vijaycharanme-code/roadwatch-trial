import React from 'react';
import { Typography, Container } from '@mui/material';

function App() {
  return (
    <Container>
      <Typography variant="h2" component="h1" gutterBottom style={{ color: '#2563EB', marginTop: '2rem' }}>
        RoadWatch Government Dashboard
      </Typography>
      <Typography variant="body1">
        Welcome to the Smart Road Governance Platform.
      </Typography>
    </Container>
  );
}

export default App;
