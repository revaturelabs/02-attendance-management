import { Chip } from '@mui/material';

const statusColorMap: Record<string, 'warning' | 'info' | 'success' | 'default' | 'error'> = {
  open: 'warning',
  pending: 'warning',
  active: 'warning',
  available: 'warning',
  in_progress: 'info',
  assigned: 'info',
  checked_in: 'info',
  resolved: 'success',
  completed: 'success',
  paid: 'success',
  approved: 'success',
  delivered: 'success',
  closed: 'default',
  retired: 'default',
  checked_out: 'default',
  rejected: 'error',
  failed: 'error',
  overdue: 'error',
  cancelled: 'error',
  absent: 'error',
};

interface StatusChipProps {
  status: string;
}

export default function StatusChip({ status }: StatusChipProps) {
  const color = statusColorMap[status] || 'default';
  const label = status
    .split('_')
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(' ');

  return <Chip label={label} color={color} size="small" />;
}
