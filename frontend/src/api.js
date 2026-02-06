import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000', // La URL de tu FastAPI
});

export const askAgent = (text) => api.post('/ask', { text });