document.getElementById('survey-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    // UI state
    const formContainer = document.getElementById('survey-container');
    const loading = document.getElementById('loading');
    const resultContainer = document.getElementById('result-container');
    const resultBadge = document.getElementById('result-badge');
    const resultText = document.getElementById('result-text');

    const formData = {
        q1: parseInt(document.getElementById('q1').value),
        q2: parseInt(document.getElementById('q2').value),
        q3: parseInt(document.getElementById('q3').value),
        q4: parseInt(document.getElementById('q4').value),
        q5: parseInt(document.getElementById('q5').value)
    };

    formContainer.classList.add('hidden');
    loading.classList.remove('hidden');

    try {
        // In Kubernetes, we hit the api-service via NodePort 30005.
        // We use the same hostname as the current page (node IP or localhost).
        const apiHost = window.location.hostname;
        const response = await fetch(`http://${apiHost}:5000/survey`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        loading.classList.add('hidden');
        resultContainer.classList.remove('hidden');

        if (data.result) {
            resultBadge.textContent = data.result.replace('_', ' ');
            resultBadge.className = 'badge ' + data.result;

            let desc = "";
            if (data.result === 'High_Energy') desc = "You're in a great flow state! Keep up the momentum.";
            else if (data.result === 'Neutral') desc = "You're steady and balanced. A good time for focused work.";
            else desc = "Your energy is low. Consider a short break or some gentle movement.";

            resultText.textContent = desc;
        } else {
            throw new Error('No result returned');
        }
    } catch (err) {
        console.error(err);
        loading.classList.add('hidden');
        formContainer.classList.remove('hidden');
        alert('Failed to connect to AI Service. Please ensure the backend is running.');
    }
});

document.getElementById('retry-btn').addEventListener('click', () => {
    document.getElementById('result-container').classList.add('hidden');
    document.getElementById('survey-container').classList.remove('hidden');
});
