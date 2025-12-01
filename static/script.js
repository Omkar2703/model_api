// Wait for the page to be fully loaded before running script
document.addEventListener('DOMContentLoaded', () => {

    // Get all the elements we need
    const predictButton = document.getElementById('predict-btn');
    const resultDiv = document.getElementById('result');
    const spinner = document.getElementById('spinner');
    
    // The main prediction function
    async function getPrediction() {
        // 1. Get values from the input boxes
        const avgRooms = document.getElementById('avg_rooms').value;
        const medIncome = document.getElementById('med_income').value;

        // 2. Clear previous result and show spinner
        resultDiv.innerHTML = '';
        resultDiv.className = ''; // Clear success/error classes
        spinner.classList.remove('hidden');

        try {
            // 3. Send data to the /predict endpoint
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    avg_rooms: parseFloat(avgRooms),
                    med_income: parseFloat(medIncome)
                })
            });

            const data = await response.json();

            // 4. Check for success or error
            if (response.ok) {
                // Format the price
                const price = (data.predicted_price * 100000).toLocaleString('en-US', {
                    style: 'currency',
                    currency: 'USD'
                });
                resultDiv.innerText = 'Predicted Price: ' + price;
                resultDiv.className = 'success';
            } else {
                throw new Error(data.error || 'Prediction failed');
            }

        } catch (error) {
            // 5. Show error message
            resultDiv.innerText = 'Error: ' + error.message;
            resultDiv.className = 'error';
        } finally {
            // 6. Hide spinner
            spinner.classList.add('hidden');
        }
    }

    // Attach the function to the button's click event
    predictButton.addEventListener('click', getPrediction);
});