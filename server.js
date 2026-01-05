const express = require('express');
const axios = require('axios');
const path = require('path');
const app = express();

app.use(express.json());
app.use(express.static('public'));
app.use('/storage', express.static('storage'));

app.get('/api/voices', async (req, res) => {
    const response = await axios.get('http://127.0.0.1:5050/voices');
    res.json(response.data);
});

app.post('/api/generate', async (req, res) => {
    const response = await axios.post('http://127.0.0.1:5050/generate', req.body);
    res.json(response.data);
});

// Replit використовує 8080 як основний порт
app.listen(8080, () => console.log('Web UI: http://localhost:8080'));
