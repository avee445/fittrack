import React, { useEffect, useState } from 'react';
import { Container, Grid, Card, CardContent, Typography, Button, Box, List, ListItem, ListItemIcon, ListItemText, Dialog, DialogTitle, DialogContent, TextField, DialogActions } from '@mui/material';
import CheckCircleIcon from '@mui/icons-material/CheckCircle';
import StarIcon from '@mui/icons-material/Star';
import CreditCardIcon from '@mui/icons-material/CreditCard';
import { toast } from 'react-toastify';
import axios from '../api/axios';

const PlansPage = () => {
    const [plans, setPlans] = useState([]);
    const [open, setOpen] = useState(false); // האם החלון פתוח
    const [selectedPlan, setSelectedPlan] = useState(null); // איזה מנוי נבחר
    const [paymentData, setPaymentData] = useState({ cardNumber: '', expiry: '', cvv: '' });

    const user = JSON.parse(localStorage.getItem('user'));

    useEffect(() => {
        const fetchPlans = async () => {
            try {
                const response = await axios.get('/plans/');
                setPlans(response.data);
            } catch (err) {
                console.error(err);
            }
        };
        fetchPlans();
    }, []);

    // פתיחת חלון תשלום
    const handleBuyClick = (plan) => {
        if (!user) {
            toast.error("יש להתחבר כדי לרכוש מנוי");
            return;
        }
        setSelectedPlan(plan);
        setOpen(true);
    };

    // ביצוע התשלום
    const handleConfirmPayment = async () => {
        // סימולציה של בדיקת תקינות
        if (paymentData.cardNumber.length < 16) {
            toast.error("מספר אשראי לא תקין");
            return;
        }

        try {
            await axios.post('/plans/purchase', {
                member_id: user.id,
                plan_id: selectedPlan.id,
                // אנחנו שולחים את זה רק בשביל ה"כאילו", השרת לא באמת מחייב
                card_fake: paymentData.cardNumber
            });

            toast.success(`תשלום על סך ₪${selectedPlan.price} עבר בהצלחה!`);
            setOpen(false);

        } catch (error) {
            toast.error("שגיאה בביצוע התשלום");
        }
    };

    return (
        <Container maxWidth="lg" sx={{ mt: 5, mb: 5 }}>
            <Typography variant="h3" align="center" gutterBottom fontWeight="bold" color="primary">
                המנויים שלנו 🏆
            </Typography>
            <Typography variant="h6" align="center" color="text.secondary" paragraph>
                בחר את המסלול המתאים לך ושלם בצורה מאובטחת
            </Typography>

            <Grid container spacing={4} alignItems="flex-end" sx={{ mt: 2 }}>
                {plans.map((plan) => (
                    <Grid item key={plan.id} xs={12} md={6}>
                        <Card sx={{
                            p: 2,
                            border: plan.type === 'monthly' ? '2px solid #1976d2' : '1px solid #ddd',
                            transform: plan.type === 'monthly' ? 'scale(1.05)' : 'scale(1)',
                            transition: '0.3s',
                            '&:hover': { boxShadow: 6 }
                        }}>
                            <CardContent>
                                <Box display="flex" justifyContent="center" mb={2}>
                                    {plan.type === 'monthly' && <StarIcon color="warning" fontSize="large" />}
                                </Box>
                                <Typography component="h2" variant="h4" align="center" color="text.primary">
                                    {plan.name}
                                </Typography>
                                <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'baseline', mb: 2 }}>
                                    <Typography component="h2" variant="h3" color="text.primary">
                                        ₪{plan.price}
                                    </Typography>
                                </Box>
                                <Typography variant="subtitle1" align="center" color="text.secondary">
                                    {plan.description}
                                </Typography>

                                <List sx={{ mt: 2 }}>
                                    {plan.features.map((line) => (
                                        <ListItem key={line} disableGutters>
                                            <ListItemIcon><CheckCircleIcon color="primary" /></ListItemIcon>
                                            <ListItemText primary={line} />
                                        </ListItem>
                                    ))}
                                </List>

                                <Button
                                    fullWidth
                                    variant={plan.type === 'monthly' ? "contained" : "outlined"}
                                    size="large"
                                    sx={{ mt: 2 }}
                                    onClick={() => handleBuyClick(plan)} // קריאה לפונקציה
                                >
                                    רכישה אונליין
                                </Button>
                            </CardContent>
                        </Card>
                    </Grid>
                ))}
            </Grid>

            {/* --- חלון תשלום (Pop-up) --- */}
            <Dialog open={open} onClose={() => setOpen(false)}>
                <DialogTitle>תשלום מאובטח 🔒</DialogTitle>
                <DialogContent>
                    <Typography gutterBottom>
                        אתה עומד לרכוש: <b>{selectedPlan?.name}</b>
                    </Typography>
                    <Typography gutterBottom sx={{ mb: 2 }}>
                        סכום לתשלום: <b>₪{selectedPlan?.price}</b>
                    </Typography>

                    <TextField
                        autoFocus
                        margin="dense"
                        label="מספר אשראי"
                        fullWidth
                        variant="outlined"
                        value={paymentData.cardNumber}
                        onChange={(e) => setPaymentData({...paymentData, cardNumber: e.target.value})}
                        placeholder="0000 0000 0000 0000"
                    />
                    <Grid container spacing={2}>
                        <Grid item xs={6}>
                            <TextField
                                margin="dense"
                                label="תוקף"
                                fullWidth
                                variant="outlined"
                                placeholder="MM/YY"
                            />
                        </Grid>
                        <Grid item xs={6}>
                            <TextField
                                margin="dense"
                                label="CVV"
                                fullWidth
                                variant="outlined"
                                placeholder="123"
                            />
                        </Grid>
                    </Grid>
                </DialogContent>
                <DialogActions>
                    <Button onClick={() => setOpen(false)} color="inherit">ביטול</Button>
                    <Button onClick={handleConfirmPayment} variant="contained" color="success" startIcon={<CreditCardIcon />}>
                        בצע תשלום
                    </Button>
                </DialogActions>
            </Dialog>

        </Container>
    );
};

export default PlansPage;