import { Box, Typography } from '@mui/material';

interface ComingSoonPageProps {
  ucName: string;
}

export default function ComingSoonPage({ ucName }: ComingSoonPageProps) {
  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        height: '60vh',
      }}
    >
      <Typography variant="h5" color="text.secondary">
        {ucName}
      </Typography>
      <Typography variant="body2" color="text.disabled" sx={{ mt: 1 }}>
        This use case is reserved for candidate implementation
      </Typography>
    </Box>
  );
}
