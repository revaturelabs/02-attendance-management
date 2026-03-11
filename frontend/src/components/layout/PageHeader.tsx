import { Box, Typography, Button } from '@mui/material';
import { useNavigate } from 'react-router-dom';

interface PageHeaderProps {
  title: string;
  actionLabel?: string;
  actionPath?: string;
}

export default function PageHeader({ title, actionLabel, actionPath }: PageHeaderProps) {
  const navigate = useNavigate();

  return (
    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
      <Typography variant="h5">{title}</Typography>
      {actionLabel && actionPath && (
        <Button variant="contained" onClick={() => navigate(actionPath)}>
          {actionLabel}
        </Button>
      )}
    </Box>
  );
}
