import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useAttendanceList } from '../hooks/useAttendance';

export default function DashboardPage() {
  const { data, total, loading } = useAttendanceList({ page: 1, limit: 100 });

  const checkedInCount = data.filter((a) => a.status === 'checked_in').length;
  const checkedOutCount = data.filter((a) => a.status === 'checked_out').length;
  const absentCount = data.filter((a) => a.status === 'absent').length;

  const stats = [
    { label: 'Total Records', value: total, color: '#1976d2' },
    { label: 'Checked In', value: checkedInCount, color: '#0288d1' },
    { label: 'Checked Out', value: checkedOutCount, color: '#2e7d32' },
    { label: 'Absent', value: absentCount, color: '#d32f2f' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </>
  );
}
