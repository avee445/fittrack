import React, { useEffect, useState } from 'react';
// --- התיקון: הוספנו את Box לרשימת הייבוא ---
import { Container, Typography, Table, TableBody, TableCell, TableContainer, TableHead, TableRow, Paper, Button, Chip, Dialog, DialogTitle, DialogContent, MenuItem, Select, FormControl, InputLabel, DialogActions, Box } from '@mui/material';
import DeleteIcon from '@mui/icons-material/Delete';
import AddShoppingCartIcon from '@mui/icons-material/AddShoppingCart';
import { toast } from 'react-toastify';
import axios from '../api/axios';

const MembersManagementPage = () => {
    const [members, setMembers] = useState([]);
    const [plans, setPlans] = useState([]);

    // משתנים עבור החלון הקופץ (קניית מנוי למתאמן)
    const [openDialog, setOpenDialog] = useState(false);
    const [selectedMemberId, setSelectedMemberId] = useState(null);
    const [selectedPlanId, setSelectedPlanId] = useState('');

    // טעינת נתונים
    useEffect(() => {
        fetchMembers();
        fetchPlans();
    }, []);

    const fetchMembers = async () => {
        try {
            const res = await axios.get('/members/all');
            setMembers(res.data);
        } catch (err) {
            toast.error("שגיאה בטעינת מתאמנים");
        }
    };

    const fetchPlans = async () => {
        try {
            const res = await axios.get('/plans/');
            setPlans(res.data);
        } catch (err) {
            console.error("Failed to load plans");
        }
    };

    // ביטול מנוי
    const handleCancelSub = async (subId) => {
        if (!window.confirm("האם אתה בטוח שברצונך לבטל את המנוי?")) return;
        try {
            await axios.post(`/subscriptions/${subId}/cancel`);
            toast.success("המנוי בוטל!");
            fetchMembers(); // רענון הטבלה
        } catch (err) {
            toast.error("שגיאה בביטול המנוי");
        }
    };

    // פתיחת חלון הוספת מנוי
    const handleOpenAddSub = (memberId) => {
        setSelectedMemberId(memberId);
        setOpenDialog(true);
    };

    // ביצוע הוספת מנוי
    const handleSubmitSub = async () => {
        if (!selectedPlanId) return;
        try {
            await axios.post('/plans/purchase', {
                member_id: selectedMemberId,
                plan_id: selectedPlanId,
                // מדלגים על אשראי כי זה המנהל מוסיף ידנית
            });
            toast.success("מנוי נוסף בהצלחה!");
            setOpenDialog(false);
            fetchMembers();
        } catch (err) {
            toast.error("שגיאה בהוספת מנוי");
        }
    };

    return (
        <Container maxWidth="lg" sx={{ mt: 5 }}>
            <Typography variant="h4" gutterBottom fontWeight="bold" color="primary">
                ניהול מתאמנים ומנויים 👥
            </Typography>

            <TableContainer component={Paper} elevation={3}>
                <Table>
                    <TableHead sx={{ bgcolor: '#eee' }}>
                        <TableRow>
                            <TableCell><b>ID</b></TableCell>
                            <TableCell><b>שם מלא</b></TableCell>
                            <TableCell><b>אימייל</b></TableCell>
                            <TableCell><b>טלפון</b></TableCell>
                            <TableCell><b>מנוי נוכחי</b></TableCell>
                            <TableCell><b>פעולות</b></TableCell>
                        </TableRow>
                    </TableHead>
                    <TableBody>
                        {members.map((m) => (
                            <TableRow key={m.id}>
                                <TableCell>{m.id}</TableCell>
                                <TableCell>{m.full_name}</TableCell>
                                <TableCell>{m.email}</TableCell>
                                <TableCell>{m.phone}</TableCell>
                                <TableCell>
                                    {m.subscription ? (
                                        <Box>
                                            <Chip label={m.subscription.plan_name} color="success" size="small" />
                                            <Typography variant="caption" display="block">
                                                עד: {m.subscription.end_date}
                                            </Typography>
                                            {m.subscription.remaining !== null && (
                                                <Typography variant="caption">
                                                    יתרה: {m.subscription.remaining}
                                                </Typography>
                                            )}
                                        </Box>
                                    ) : (
                                        <Chip label="ללא מנוי" color="error" size="small" variant="outlined" />
                                    )}
                                </TableCell>
                                <TableCell>
                                    {m.subscription ? (
                                        <Button
                                            color="error"
                                            size="small"
                                            startIcon={<DeleteIcon />}
                                            onClick={() => handleCancelSub(m.subscription.id)}
                                        >
                                            ביטול מנוי
                                        </Button>
                                    ) : (
                                        <Button
                                            color="primary"
                                            variant="contained"
                                            size="small"
                                            startIcon={<AddShoppingCartIcon />}
                                            onClick={() => handleOpenAddSub(m.id)}
                                        >
                                            הוסף מנוי
                                        </Button>
                                    )}
                                </TableCell>
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </TableContainer>

            {/* --- חלון קופץ להוספת מנוי --- */}
            <Dialog open={openDialog} onClose={() => setOpenDialog(false)} fullWidth>
                <DialogTitle>הוספת מנוי ידנית</DialogTitle>
                <DialogContent sx={{ pt: 2 }}>
                    <FormControl fullWidth sx={{ mt: 1 }}>
                        <InputLabel>בחר תוכנית מנוי</InputLabel>
                        <Select
                            value={selectedPlanId}
                            label="בחר תוכנית מנוי"
                            onChange={(e) => setSelectedPlanId(e.target.value)}
                        >
                            {plans.map((p) => (
                                <MenuItem key={p.id} value={p.id}>
                                    {p.name} - ₪{p.price}
                                </MenuItem>
                            ))}
                        </Select>
                    </FormControl>
                </DialogContent>
                <DialogActions>
                    <Button onClick={() => setOpenDialog(false)}>ביטול</Button>
                    <Button onClick={handleSubmitSub} variant="contained" color="success">
                        אשר הוספה
                    </Button>
                </DialogActions>
            </Dialog>

        </Container>
    );
};

export default MembersManagementPage;