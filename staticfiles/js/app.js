// Small UI interactions and quiz helpers

document.addEventListener('DOMContentLoaded', () => {
    // Animate cards/buttons on load
    document.querySelectorAll('.fade-on-load').forEach(el => {
        el.classList.add('fade-in');
    });

    // Hint reveal on quiz page
    const hintBtn = document.getElementById('hint-btn');
    const hintBox = document.getElementById('hint-box');
    if (hintBtn && hintBox) {
        hintBtn.addEventListener('click', () => {
            hintBox.hidden = !hintBox.hidden;
            if (!hintBox.hidden) {
                hintBox.classList.remove('pop');
                // force reflow to restart animation
                void hintBox.offsetWidth;
                hintBox.classList.add('pop');
            }
        });
    }

    // Answer reveal on quiz page
    const answerBtn = document.getElementById('answer-btn');
    const answerBox = document.getElementById('answer-box');
    if (answerBtn && answerBox) {
        answerBtn.addEventListener('click', () => {
            answerBox.hidden = !answerBox.hidden;
            if (!answerBox.hidden) {
                answerBox.classList.remove('pop');
                // force reflow to restart animation
                void answerBox.offsetWidth;
                answerBox.classList.add('pop');
                answerBtn.textContent = 'Hide Answer';
            } else {
                answerBtn.textContent = 'Show Answer';
            }
        });
    }

    // Enter to Next on quiz page when focused on answer input
    const answerInput = document.querySelector('input[name="answer"]');
    const nextBtn = document.querySelector('button[name="next"], button[name="submit"]');
    if (answerInput && nextBtn) {
        answerInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                nextBtn.click();
            }
        });
    }

    // Quiz setup: sync number input, slider, and +/- buttons
    const numInput = document.getElementById('num_input');
    const numSlider = document.getElementById('num_words');
    const btnInc = document.getElementById('num-inc');
    const btnDec = document.getElementById('num-dec');
    function clamp(val, min, max) {
        return Math.max(min, Math.min(max, val));
    }
    function sync(from) {
        if (!numInput || !numSlider) return;
        const min = parseInt(numSlider.min || '1', 10);
        const max = parseInt(numSlider.max || '1', 10);
        if (from === 'input') {
            numSlider.value = clamp(parseInt(numInput.value || '1', 10), min, max);
            numInput.value = numSlider.value;
        } else if (from === 'slider') {
            numInput.value = numSlider.value;
        }
    }
    if (numInput && numSlider) {
        numInput.addEventListener('input', () => sync('input'));
        numSlider.addEventListener('input', () => sync('slider'));
        if (btnInc) btnInc.addEventListener('click', () => { numInput.value = parseInt(numInput.value || '1', 10) + 1; sync('input'); });
        if (btnDec) btnDec.addEventListener('click', () => { numInput.value = parseInt(numInput.value || '1', 10) - 1; sync('input'); });
        // initialize
        sync('slider');
    }
});


