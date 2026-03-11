import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Tooltip,
  Typography,
  Skeleton,
  TablePagination,
} from '@mui/material';
import VisibilityIcon from '@mui/icons-material/Visibility';
import { useNavigate } from 'react-router-dom';
import { Attendance } from '../../types/attendance.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate, formatDuration } from '../../utils/formatters';

interface AttendanceListProps {
  data: Attendance[];
  total: number;
  page: number;
  limit: number;
  loading: boolean;
  error: string | null;
  onPageChange: (page: number) => void;
  onLimitChange: (limit: number) => void;
}

export default function AttendanceList({
  data,
  total,
  page,
  limit,
  loading,
  error,
  onPageChange,
  onLimitChange,
}: AttendanceListProps) {
  const navigate = useNavigate();

  if (error) return <ErrorAlert message={error} />;

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Attendance #</TableCell>
              <TableCell>Employee ID</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Check In</TableCell>
              <TableCell>Check Out</TableCell>
              <TableCell>Duration</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {loading
              ? Array.from({ length: 5 }).map((_, i) => (
                  <TableRow key={i}>
                    {Array.from({ length: 7 }).map((_, j) => (
                      <TableCell key={j}>
                        <Skeleton />
                      </TableCell>
                    ))}
                  </TableRow>
                ))
              : data.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={7} align="center">
                      <Typography color="text.secondary" sx={{ py: 3 }}>
                        No records found
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  data.map((record) => (
                    <TableRow key={record._id} hover>
                      <TableCell>{record.attendance_number}</TableCell>
                      <TableCell>{record.employee_id}</TableCell>
                      <TableCell>
                        <StatusChip status={record.status} />
                      </TableCell>
                      <TableCell>{formatDate(record.check_in_time)}</TableCell>
                      <TableCell>
                        {record.check_out_time ? formatDate(record.check_out_time) : '-'}
                      </TableCell>
                      <TableCell>{formatDuration(record.duration_minutes)}</TableCell>
                      <TableCell>
                        <Tooltip title="View">
                          <IconButton
                            size="small"
                            onClick={() => navigate(`/attendance/${record._id}`)}
                          >
                            <VisibilityIcon />
                          </IconButton>
                        </Tooltip>
                      </TableCell>
                    </TableRow>
                  ))
                )}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        component="div"
        count={total}
        page={page - 1}
        onPageChange={(_, newPage) => onPageChange(newPage + 1)}
        rowsPerPage={limit}
        onRowsPerPageChange={(e) => onLimitChange(parseInt(e.target.value, 10))}
        rowsPerPageOptions={[5, 10, 25]}
      />
    </Paper>
  );
}
