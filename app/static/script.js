document.addEventListener('DOMContentLoaded', function () {
    const menuToggle = document.querySelector('.menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');

    menuToggle.addEventListener('click', function () {
        // Ajoute ou retire les classes pour l'effet de glissement
        sidebar.classList.toggle('hidden');
        mainContent.classList.toggle('full-width');
    });
});
