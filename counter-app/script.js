let count = 0;
const counterDisplay = document.getElementById('counter');
const decreaseBtn = document.getElementById('decreaseBtn');
const increaseBtn = document.getElementById('increaseBtn');

function updateDisplay() {
    counterDisplay.textContent = count;
}

decreaseBtn.addEventListener('click', () => {
    count--;
    updateDisplay();
});

increaseBtn.addEventListener('click', () => {
    count++;
    updateDisplay();
});