const express = require('express');
const app = express();
const port = 3000

app.get('/api/weather/:city', (req,res) => {
	res.json({ city: req.params.city, temperature: "20°", condition: "Sunny"});
});

app.get('/health', (req, res) => {
	res.status(200).send('OK);
});

app.listen(port, () => {
	console.log('API météo lancée sur http://localhost:${port}');
});