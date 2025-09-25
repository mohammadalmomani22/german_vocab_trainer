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
});


