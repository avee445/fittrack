import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ToastContainer } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';

// ייבוא כל הרכיבים והדפים
import Navbar from './components/Navbar';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage'; // הדף החדש
import DashboardPage from './pages/DashboardPage';
import ClassesPage from './pages/ClassesPage';
import PlansPage from './pages/PlansPage';
import HomePage from './pages/HomePage';
import MembersManagementPage from './pages/MembersManagementPage'; // <--- הוסף את זה למעלה
function App() {
  return (
    <Router>
      <ToastContainer position="top-right" autoClose={3000} />

      {/* התפריט העליון */}
      <Navbar />

      <div className="App">
        <Routes>
            {/* דף הבית */}
            <Route path="/" element={<HomePage />} />

            {/* אימות והרשמה */}
            <Route path="/login" element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />

            {/* האפליקציה הראשית */}
            <Route path="/dashboard" element={<DashboardPage />} />
            <Route path="/classes" element={<ClassesPage />} />
            <Route path="/plans" element={<PlansPage />} />
            <Route path="/admin/members" element={<MembersManagementPage />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;