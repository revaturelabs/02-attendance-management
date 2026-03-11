import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import AttendanceForm from '../components/attendance/AttendanceForm';
import { useCheckIn } from '../hooks/useAttendance';

export default function CheckInPage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useCheckIn();

  const handleSubmit = async (data: any) => {
    await mutate(data);
  };

  return (
    <>
      <PageHeader title="Record Check-In" />
      <AttendanceForm onSubmit={handleSubmit} loading={loading} error={error} />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/attendance')}
      >
        <Alert severity="success" variant="filled">
          Check-in recorded successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
