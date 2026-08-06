document.addEventListener('DOMContentLoaded', function () {
    var openBtn = document.getElementById('how-it-works-btn');
    var overlay = document.getElementById('how-it-works-modal');
    var closeBtn = document.getElementById('modal-close-btn');
    var iframe = document.getElementById('modal-video');

    if (!openBtn || !overlay || !closeBtn || !iframe) return;

    function openModal() {
        iframe.src = iframe.dataset.src + '?autoplay=1';
        overlay.hidden = false;
    }

    function closeModal() {
        overlay.hidden = true;
        iframe.src = '';
    }

    openBtn.addEventListener('click', openModal);
    closeBtn.addEventListener('click', closeModal);

    overlay.addEventListener('click', function (event) {
        if (event.target === overlay) {
            closeModal();
        }
    });
});
