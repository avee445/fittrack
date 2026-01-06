import axios from 'axios';

const instance = axios.create({
    // הכתובת של השרת שלך ב-Render
    baseURL: 'https://fittrack-api-q0b4.onrender.com'
});

export default instance;