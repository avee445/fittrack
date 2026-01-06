import React, { useState } from 'react';
import { Container, Paper, TextField, Button, Typography, Box, Avatar } from '@mui/material';
import LockOutlinedIcon from '@mui/icons-material/LockOutlined';
import { useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import axios from '../api/axios';

const LoginPage = () => {
    const navigate = useNavigate();
    const [formData, setFormData] = useState({
        email: '',
        password: ''
    });

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            // שליחת בקשת התחברות לשרת
            const response = await axios.post('/auth/login', formData);

            // שמירת פרטי המשתמש בדפדפן (כדי שנזכור שהוא מחובר)
            localStorage.setItem('user', JSON.stringify(response.data.user));

            toast.success("התחברת בהצלחה!");

            // מעבר לדף הדשבורד
            navigate('/dashboard');
        } catch (error) {
            toast.error(error.response?.data?.error || "שגיאה בהתחברות");
        }
    };

    return (
        <Container maxWidth="xs" sx={{ mt: 8 }}>
            <Paper elevation={3} sx={{ p: 4, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>

                {/* אייקון מנעול בראש הדף */}
                <Avatar sx={{ m: 1, bgcolor: 'primary.main' }}>
                    <LockOutlinedIcon />
                </Avatar>

                <Typography component="h1" variant="h5">
                    כניסה למערכת
                </Typography>

                <Box component="form" onSubmit={handleSubmit} sx={{ mt: 1, width: '100%' }}>
                    <TextField
                        margin="normal"
                        required
                        fullWidth
                        label="כתובת אימייל"
                        name="email"
                        autoComplete="email"
                        autoFocus
                        value={formData.email}
                        onChange={handleChange}
                    />
                    <TextField
                        margin="normal"
                        required
                        fullWidth
                        label="סיסמה"
                        name="password"
                        type="password"
                        autoComplete="current-password"
                        value={formData.password}
                        onChange={handleChange}
                    />

                    <Button
                        type="submit"
                        fullWidth
                        variant="contained"
                        sx={{ mt: 3, mb: 2, height: '45px' }}
                    >
                        התחבר
                    </Button>

                    {/* --- הכפתור החדש למעבר להרשמה --- */}
                    <Button
                        fullWidth
                        variant="text"
                        onClick={() => navigate('/register')}
                    >
                        אין לך חשבון? הירשם עכשיו
                    </Button>
                </Box>
            </Paper>
        </Container>
    );
};

export default LoginPage;