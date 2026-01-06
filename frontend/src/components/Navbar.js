import React from 'react';
import { AppBar, Toolbar, Typography, Button, Box } from '@mui/material';
import { Link, useNavigate } from 'react-router-dom';
import FitnessCenterIcon from '@mui/icons-material/FitnessCenter';

const Navbar = () => {
    const navigate = useNavigate();
    // בדיקה אם יש משתמש מחובר
    const user = JSON.parse(localStorage.getItem('user'));

    const handleLogout = () => {
        localStorage.removeItem('user');
        navigate('/login');
    };

    return (
        <AppBar position="static">
            <Toolbar>
                <FitnessCenterIcon sx={{ mr: 2 }} />
                <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
                    FitTrack
                </Typography>

                {/* מציגים את התפריט רק אם המשתמש מחובר */}
                {user && (
                    <Box sx={{ display: 'flex', alignItems: 'center' }}>
                        <Button color="inherit" component={Link} to="/dashboard">בית</Button>
                        <Button color="inherit" component={Link} to="/classes">שיעורים</Button>
                        <Button color="inherit" component={Link} to="/plans">מחירון</Button>

                        {/* כפתור הניהול החדש */}
                        <Button
                            color="inherit"
                            component={Link}
                            to="/admin/members"
                            sx={{ border: '1px solid white', ml: 1, mr: 1 }}
                        >
                            ניהול
                        </Button>

                        <Button
                            color="inherit"
                            onClick={handleLogout}
                            sx={{ bgcolor: 'rgba(255,255,255,0.2)', ml: 2 }}
                        >
                            התנתק
                        </Button>
                    </Box>
                )}
            </Toolbar>
        </AppBar>
    );
};

export default Navbar;