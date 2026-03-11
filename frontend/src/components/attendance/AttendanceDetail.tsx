import { Box, Typography, Paper, Grid, Divider, Skeleton } from '@mui/material';
import { Attendance } from '../../types/attendance.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate, formatDuration } from '../../utils/formatters';

interface AttendanceDetailProps {
  data: Attendance | null;
  loading: boolean;
  error: string | null;
}

export default function AttendanceDetail({ data, loading, error }: AttendanceDetailProps) {
  if (error) return <ErrorAlert message={error} />;
  if (loading) {
    return (
      <Paper sx={{ p: 3 }}>
        {Array.from({ length: 6 }).map((_, i) => (
          <Skeleton key={i} height={40} sx={{ mb: 1 }} />
        ))}
      </Paper>
    );
  }
  if (!data) return null;

  return (
    <Paper sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom>
        {data.attendance_number}
      </Typography>
      <Divider sx={{ mb: 2 }} />
      <Grid container spacing={2}>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Employee ID
          </Typography>
          <Typography>{data.employee_id}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Status
          </Typography>
          <StatusChip status={data.status} />
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Check In
          </Typography>
          <Typography>{formatDate(data.check_in_time)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Check Out
          </Typography>
          <Typography>
            {data.check_out_time ? formatDate(data.check_out_time) : '-'}
          </Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Duration
          </Typography>
          <Typography>{formatDuration(data.duration_minutes)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Created By
          </Typography>
          <Typography>{data.created_by_name}</Typography>
        </Grid>
        {data.notes && (
          <Grid item xs={12}>
            <Typography variant="subtitle2" color="text.secondary">
              Notes
            </Typography>
            <Typography sx={{ whiteSpace: 'pre-wrap' }}>{data.notes}</Typography>
          </Grid>
        )}
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Created At
          </Typography>
          <Typography>{formatDate(data.created_at)}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Updated At
          </Typography>
          <Typography>{formatDate(data.updated_at)}</Typography>
        </Grid>
      </Grid>
    </Paper>
  );
}
