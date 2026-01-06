import React, { useEffect, useState } from 'react';
import { Container, Grid, Card, CardContent, Typography, Button, Box, Chip } from '@mui/material';
import { toast } from 'react-toastify';
import axios from '../api/axios';

const ClassesPage = () => {
    const [classes, setClasses] = useState([]);
    const user = JSON.parse(localStorage.getItem('user'));

    // בטעינת הדף - נשלוף את השיעורים מהשרת
    useEffect(() => {
        fetchClasses();
    }, []);

    const fetchClasses = async () => {
        try {
            const response = await axios.get('/classes/');
            setClasses(response.data);
        } catch (error) {
            toast.error("שגיאה בטעינת השיעורים");
        }
    };

    const handleRegister = async (sessionId) => {
        try {
            // שליחת בקשת הרשמה לשרת
            await axios.post(`/classes/${sessionId}/register`, { member_id: user.id });
            toast.success("נרשמת בהצלחה!");
            // רענון הרשימה כדי לראות שהמקום נתפס
            fetchClasses();
        } catch (error) {
            toast.error(error.response?.data?.error || "שגיאה בהרשמה");
        }
    };

    // פונקציית עזר להצגת תאריך בעברית
    const formatDate = (dateString) => {
        return new Date(dateString).toLocaleString('he-IL', {
            weekday: 'long', day: 'numeric', month: 'numeric', hour: '2-digit', minute: '2-digit'
        });
    };

    return (
        <Container maxWidth="md" sx={{ mt: 4 }}>
            <Typography variant="h4" gutterBottom align="center" sx={{ mb: 4, fontWeight: 'bold', color: '#1976d2' }}>
                מערכת שעות וחוגים 📅
            </Typography>

            <Grid container spacing={3}>
                {classes.map((c) => (
                    <Grid item xs={12} sm={6} md={4} key={c.id}>
                        <Card elevation={4} sx={{ borderRadius: '15px', position: 'relative' }}>
                            <CardContent>
                                <Typography variant="h5" component="div" gutterBottom fontWeight="bold">
                                    {c.title}
                                </Typography>

                                <Chip label={`מאמן: ${c.trainer_name}`} color="primary" variant="outlined" size="small" sx={{ mb: 2 }} />

                                <Typography variant="body1" color="text.secondary" sx={{ mb: 2 }}>
                                    🕐 {formatDate(c.start_time)}
                                </Typography>

                                {/* הצגת תפוסה (כמה נרשמו מתוך כמה מקום יש) */}
                                <Box sx={{ mt: 2, mb: 2, bgcolor: '#f5f5f5', borderRadius: '5px', p: 1 }}>
                                    <Typography variant="body2" fontWeight="bold" align="center">
                                        נרשמים: {c.registered} / {c.capacity}
                                    </Typography>
                                </Box>

                                <Button
                                    variant="contained"
                                    fullWidth
                                    size="large"
                                    // אם מלא - הכפתור יהפוך לכתום (המתנה)
                                    color={c.registered >= c.capacity ? "warning" : "success"}
                                    onClick={() => handleRegister(c.id)}
                                >
                                    {c.registered >= c.capacity ? "היכנס לרשימת המתנה" : "הירשם לשיעור"}
                                </Button>
                            </CardContent>
                        </Card>
                    </Grid>
                ))}
            </Grid>
        </Container>
    );
};

export default ClassesPage;