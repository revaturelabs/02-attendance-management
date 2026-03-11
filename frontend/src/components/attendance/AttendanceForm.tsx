import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  Box,
  TextField,
  Button,
  CircularProgress,
  Alert,
} from '@mui/material';

const checkInSchema = z.object({
  employee_id: z.string().min(1, 'Employee ID is required'),
  notes: z.string().max(500).optional(),
});

type CheckInFormData = z.infer<typeof checkInSchema>;

interface AttendanceFormProps {
  onSubmit: (data: CheckInFormData) => Promise<void>;
  loading: boolean;
  error: string | null;
}

export default function AttendanceForm({ onSubmit, loading, error }: AttendanceFormProps) {
  const {
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<CheckInFormData>({
    resolver: zodResolver(checkInSchema),
    defaultValues: {
      employee_id: '',
      notes: '',
    },
  });

  return (
    <Box component="form" onSubmit={handleSubmit(onSubmit)} sx={{ maxWidth: 600 }}>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Controller
        name="employee_id"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Employee ID"
            fullWidth
            margin="normal"
            error={!!errors.employee_id}
            helperText={errors.employee_id?.message}
          />
        )}
      />

      <Controller
        name="notes"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Notes (optional)"
            fullWidth
            multiline
            rows={3}
            margin="normal"
            error={!!errors.notes}
            helperText={errors.notes?.message}
          />
        )}
      />

      <Button
        type="submit"
        variant="contained"
        sx={{ mt: 2 }}
        disabled={loading}
        startIcon={loading ? <CircularProgress size={20} /> : null}
      >
        {loading ? 'Checking in...' : 'Check In'}
      </Button>
    </Box>
  );
}
