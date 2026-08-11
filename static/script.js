document.getElementById('predictionForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const submitBtn = document.getElementById('submitBtn');
    const resultCard = document.getElementById('resultCard');
    const resultValue = document.getElementById('resultValue');

    submitBtn.style.opacity = '0.7';
    submitBtn.innerText = 'Analyzing Parameters...';

    const payload = {
        alcohol: parseFloat(document.getElementById('alcohol').value),
        malic_acid: parseFloat(document.getElementById('malic_acid').value),
        ash: parseFloat(document.getElementById('ash').value),
        alcalinity_of_ash: parseFloat(document.getElementById('alcalinity_of_ash').value),
        magnesium: parseFloat(document.getElementById('magnesium').value),
        total_phenols: parseFloat(document.getElementById('total_phenols').value),
        flavanoids: parseFloat(document.getElementById('flavanoids').value),
        nonflavanoid_phenols: parseFloat(document.getElementById('nonflavanoid_phenols').value),
        proanthocyanins: parseFloat(document.getElementById('proanthocyanins').value),
        color_intensity: parseFloat(document.getElementById('color_intensity').value),
        hue: parseFloat(document.getElementById('hue').value),
        od280: parseFloat(document.getElementById('od280').value),
        proline: parseFloat(document.getElementById('proline').value)
    };

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (data.status === 'success') {
            resultCard.classList.remove('hidden');
            resultValue.innerText = `Class ${data.prediction}`;
        } else {
            alert('Error: ' + data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Server Connection Failed!');
    } finally {
        submitBtn.style.opacity = '1';
        submitBtn.innerText = 'Run Model Prediction';
    }
});