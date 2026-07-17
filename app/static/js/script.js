// toggle sidebar
document.addEventListener('DOMContentLoaded', function () {
    const menuToggle = document.querySelector('.menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');

    menuToggle.addEventListener('click', function () {
        sidebar.classList.toggle('hidden');
        mainContent.classList.toggle('full-width');
    });
});

// flash messages
document.querySelectorAll(".close-flash").forEach(button => {

    button.addEventListener("click", () => {
        button.parentElement.remove();
    });

<<<<<<< HEAD
});
=======
});
>>>>>>> origin/Vyjin
