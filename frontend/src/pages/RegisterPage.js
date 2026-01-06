import React, { useState } from 'react';
import { Container, Paper, TextField, Button, Typography, Box } from '@mui/material';
import { useNavigate } from 'react-router-dom';
import PersonAddIcon from '@mui/icons-material/PersonAdd';
import { toast } from 'react-toastify';
import axios from '../api/axios';

const RegisterPage = () => {
    const navigate = useNavigate();
    const [formData, setFormData] = useState({
        full_name: '',
        email: '',
        password: '',
        phone: ''
    });

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            await axios.post('/auth/register', formData);
            toast.success("ההרשמה הצליחה! אנא התחבר.");
            navigate('/login'); // מעבר לדף התחברות
        } catch (error) {
            toast.error(error.response?.data?.error || "שגיאה בהרשמה");
        }
    };

    return (
        <Container maxWidth="xs" sx={{ mt: 8 }}>
            <Paper elevation={3} sx={{ p: 4, display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
                <Box sx={{ bgcolor: 'secondary.main', p: 1, borderRadius: '50%', mb: 2 }}>
                    <PersonAddIcon sx={{ color: 'white', fontSize: 30 }} />
                </Box>
                <Typography component="h1" variant="h5" sx={{ mb: 3 }}>
                    הרשמה למערכת
                </Typography>

                <Box component="form" onSubmit={handleSubmit} sx={{ width: '100%' }}>
                    <TextField
                        margin="normal" required fullWidth label="שם מלא"
                        name="full_name" autoFocus
                        value={formData.full_name} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" required fullWidth label="אימייל"
                        name="email" type="email"
                        value={formData.email} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" fullWidth label="טלפון (אופציונלי)"
                        name="phone"
                        value={formData.phone} onChange={handleChange}
                    />
                    <TextField
                        margin="normal" required fullWidth label="סיסמה"
                        name="password" type="password"
                        value={formData.password} onChange={handleChange}
                    />

                    <Button type="submit" fullWidth variant="contained" sx={{ mt: 3, mb: 2, height: '45px' }}>
                        הירשם
                    </Button>

                    <Button fullWidth onClick={() => navigate('/login')}>
                        כבר יש לך חשבון? התחבר כאן
                    </Button>
                </Box>
            </Paper>
        </Container>
    );
};

export default RegisterPage;