import React from 'react';
import { Container, Typography, Box, Button, Grid, Paper, Stack } from '@mui/material';
import WhatsAppIcon from '@mui/icons-material/WhatsApp';
import AccessTimeIcon from '@mui/icons-material/AccessTime';
import LocationOnIcon from '@mui/icons-material/LocationOn';
import { useNavigate } from 'react-router-dom';

const HomePage = () => {
    const navigate = useNavigate();

    return (
        <Box>
            {/* Hero Section - החלק העליון */}
            <Box sx={{ bgcolor: '#1976d2', color: 'white', p: 8, textAlign: 'center' }}>
                <Typography variant="h2" fontWeight="bold" gutterBottom>
                    ברוכים הבאים ל-FitTrack
                </Typography>
                <Typography variant="h5" paragraph>
                    המקום שלך להגיע לתוצאות. אימונים אישיים, קבוצות קטנות ואווירה מנצחת.
                </Typography>
                <Stack direction="row" spacing={2} justifyContent="center" mt={4}>
                    <Button variant="contained" color="secondary" size="large" onClick={() => navigate('/plans')}>
                        למחירון שלנו
                    </Button>
                    <Button variant="outlined" color="inherit" size="large" onClick={() => navigate('/classes')}>
                        למערכת השעות
                    </Button>
                </Stack>
            </Box>

            <Container maxWidth="lg" sx={{ mt: 6, mb: 6 }}>
                <Grid container spacing={4}>

                    {/* שעות פעילות */}
                    <Grid item xs={12} md={4}>
                        <Paper elevation={3} sx={{ p: 3, height: '100%', textAlign: 'center' }}>
                            <AccessTimeIcon sx={{ fontSize: 60, color: '#1976d2', mb: 2 }} />
                            <Typography variant="h5" gutterBottom>שעות פעילות</Typography>
                            <Typography>א' - ה': 06:00 - 23:00</Typography>
                            <Typography>יום ו': 06:00 - 16:00</Typography>
                            <Typography>שבת: 18:00 - 23:00</Typography>
                        </Paper>
                    </Grid>

                    {/* קהילה ו-WhatsApp */}
                    <Grid item xs={12} md={4}>
                        <Paper elevation={3} sx={{ p: 3, height: '100%', textAlign: 'center', bgcolor: '#e8f5e9' }}>
                            <WhatsAppIcon sx={{ fontSize: 60, color: '#2e7d32', mb: 2 }} />
                            <Typography variant="h5" gutterBottom>הקהילה שלנו</Typography>
                            <Typography paragraph>
                                הצטרפו לקבוצת הוואטסאפ שלנו לעדכונים, טיפים ומוטיבציה!
                            </Typography>
                            <Button
                                variant="contained"
                                color="success"
                                startIcon={<WhatsAppIcon />}
                                href="https://wa.me/" // כאן שמים לינק אמיתי
                                target="_blank"
                            >
                                הצטרפות לקבוצה
                            </Button>
                        </Paper>
                    </Grid>

                    {/* מיקום */}
                    <Grid item xs={12} md={4}>
                        <Paper elevation={3} sx={{ p: 3, height: '100%', textAlign: 'center' }}>
                            <LocationOnIcon sx={{ fontSize: 60, color: '#d32f2f', mb: 2 }} />
                            <Typography variant="h5" gutterBottom>איפה אנחנו?</Typography>
                            <Typography>רחוב הברזל 1, עמק יזרעאל</Typography>
                            <Typography>קומה 2 (מעל הסופר)</Typography>
                            <Button sx={{ mt: 2 }}>נווט אלינו ב-Waze</Button>
                        </Paper>
                    </Grid>

                </Grid>
            </Container>
        </Box>
    );
};

export default HomePage;