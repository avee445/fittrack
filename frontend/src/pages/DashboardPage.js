import React, { useEffect, useState } from 'react';
import { Container, Grid, Card, CardContent, Typography, Button, Box, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Paper, Chip } from '@mui/material';
import { useNavigate } from 'react-router-dom';
import PeopleIcon from '@mui/icons-material/People';
import AttachMoneyIcon from '@mui/icons-material/AttachMoney';
import FitnessCenterIcon from '@mui/icons-material/FitnessCenter';
import QrCodeScannerIcon from '@mui/icons-material/QrCodeScanner';
import DeleteIcon from '@mui/icons-material/Delete';
import { toast } from 'react-toastify';
import axios from '../api/axios';

const DashboardPage = () => {
    const navigate = useNavigate();
    const [user, setUser] = useState(null);
    const [myClasses, setMyClasses] = useState([]);
    const [stats, setStats] = useState({
        total_members: 0,
        active_members: 0,
        total_revenue: 0
    });

    useEffect(() => {
        const loggedUser = JSON.parse(localStorage.getItem('user'));
        if (!loggedUser) {
            navigate('/login');
            return;
        }
        setUser(loggedUser);
        fetchStats();
        fetchMyClasses(loggedUser.id);
    }, [navigate]);

    const fetchStats = async () => {
        try {
            const response = await axios.get('/reports/dashboard');
            setStats(response.data);
        } catch (err) {
            console.error("Error fetching stats");
        }
    };

    const fetchMyClasses = async (userId) => {
        try {
            const response = await axios.get(`/members/${userId}/enrollments`);
            setMyClasses(response.data);
        } catch (error) {
            console.error("Error fetching enrollments");
        }
    };

    const handleCheckIn = async () => {
        try {
            const response = await axios.post(`/members/${user.id}/checkin`);
            toast.success(`ברוך הבא! ${response.data.message}`);
        } catch (error) {
            toast.error(error.response?.data?.reason || "הכניסה נדחתה");
        }
    };

    const handleCancelClass = async (sessionId) => {
        if (!window.confirm("האם אתה בטוח שברצונך לבטל את הרישום?")) return;

        try {
            await axios.post(`/classes/${sessionId}/cancel`, { member_id: user.id });
            toast.info("הרישום בוטל בהצלחה");
            fetchMyClasses(user.id);
        } catch (error) {
            toast.error("שגיאה בביטול הרישום");
        }
    };

    const formatDate = (dateString) => {
        return new Date(dateString).toLocaleString('he-IL', {
            weekday: 'long', day: 'numeric', month: 'numeric', hour: '2-digit', minute: '2-digit'
        });
    };

    if (!user) return null;

    return (
        <Container maxWidth="lg" style={{ marginTop: '40px', marginBottom: '40px' }}>
            {/* כותרת וכפתור Check-in */}
            <Box display="flex" justifyContent="space-between" alignItems="center" mb={4}>
                <Typography variant="h4" fontWeight="bold">
                    שלום, {user.name} 👋
                </Typography>

                <Button
                    variant="contained"
                    color="secondary"
                    size="large"
                    startIcon={<QrCodeScannerIcon />}
                    onClick={handleCheckIn}
                    sx={{ borderRadius: '25px', padding: '10px 30px' }}
                >
                    כניסה מהירה (Check-in)
                </Button>
            </Box>

            {/* סטטיסטיקות מלאות (כל ה-3) */}
            <Grid container spacing={3} sx={{ mb: 4 }}>
                <Grid item xs={12} md={4}>
                    <Card sx={{ bgcolor: '#e3f2fd' }}>
                        <CardContent>
                            <Box display="flex" alignItems="center">
                                <PeopleIcon color="primary" fontSize="large" />
                                <Box ml={2}>
                                    <Typography variant="body2" color="textSecondary">סה"כ מתאמנים</Typography>
                                    <Typography variant="h5" fontWeight="bold">{stats.total_members}</Typography>
                                </Box>
                            </Box>
                        </CardContent>
                    </Card>
                </Grid>

                <Grid item xs={12} md={4}>
                    <Card sx={{ bgcolor: '#e8f5e9' }}>
                        <CardContent>
                            <Box display="flex" alignItems="center">
                                <FitnessCenterIcon color="success" fontSize="large" />
                                <Box ml={2}>
                                    <Typography variant="body2" color="textSecondary">מתאמנים פעילים</Typography>
                                    <Typography variant="h5" fontWeight="bold">{stats.active_members}</Typography>
                                </Box>
                            </Box>
                        </CardContent>
                    </Card>
                </Grid>

                <Grid item xs={12} md={4}>
                    <Card sx={{ bgcolor: '#fff3e0' }}>
                        <CardContent>
                            <Box display="flex" alignItems="center">
                                <AttachMoneyIcon color="warning" fontSize="large" />
                                <Box ml={2}>
                                    <Typography variant="body2" color="textSecondary">הכנסות</Typography>
                                    <Typography variant="h5" fontWeight="bold">₪{stats.total_revenue}</Typography>
                                </Box>
                            </Box>
                        </CardContent>
                    </Card>
                </Grid>
            </Grid>

            {/* טבלה: השיעורים שלי */}
            <Typography variant="h5" gutterBottom sx={{ mb: 2, fontWeight: 'bold', color: '#1976d2' }}>
                השיעורים הקרובים שלי 📅
            </Typography>

            {myClasses.length === 0 ? (
                <Paper sx={{ p: 4, textAlign: 'center', bgcolor: '#f5f5f5' }}>
                    <Typography variant="body1" color="text.secondary" paragraph>
                        עדיין לא נרשמת לשיעורים. זה הזמן להתחיל!
                    </Typography>
                    <Button variant="outlined" onClick={() => navigate('/classes')}>
                        לרשימת השיעורים
                    </Button>
                </Paper>
            ) : (
                <TableContainer component={Paper} elevation={3} sx={{ mb: 4 }}>
                    <Table>
                        <TableHead sx={{ bgcolor: '#f8f9fa' }}>
                            <TableRow>
                                <TableCell><b>שם השיעור</b></TableCell>
                                <TableCell><b>מאמן</b></TableCell>
                                <TableCell><b>מועד</b></TableCell>
                                <TableCell><b>סטטוס</b></TableCell>
                                <TableCell align="center"><b>פעולות</b></TableCell>
                            </TableRow>
                        </TableHead>
                        <TableBody>
                            {myClasses.map((cls) => (
                                <TableRow key={cls.session_id}>
                                    <TableCell>{cls.title}</TableCell>
                                    <TableCell>{cls.trainer}</TableCell>
                                    <TableCell>{formatDate(cls.start_time)}</TableCell>
                                    <TableCell>
                                        {cls.status === 'waitlist' ?
                                            <Chip label="רשימת המתנה" color="warning" size="small" /> :
                                            <Chip label="רשום" color="success" size="small" />
                                        }
                                    </TableCell>
                                    <TableCell align="center">
                                        <Button
                                            variant="outlined"
                                            color="error"
                                            size="small"
                                            startIcon={<DeleteIcon />}
                                            onClick={() => handleCancelClass(cls.session_id)}
                                        >
                                            ביטול
                                        </Button>
                                    </TableCell>
                                </TableRow>
                            ))}
                        </TableBody>
                    </Table>
                </TableContainer>
            )}

            <Button
                variant="contained"
                size="large"
                fullWidth
                onClick={() => navigate('/classes')}
                sx={{ height: '55px', fontSize: '1.2rem', mt: 2 }}
            >
                מעבר ללוח השיעורים והרשמה ➕
            </Button>
        </Container>
    );
};

export default DashboardPage;