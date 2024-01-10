const hamBurger = document.querySelector(".toggle-btn");
const sidebar = document.querySelector("#sidebar");
const overlay = document.querySelector("#overlay");

hamBurger.addEventListener("click", function () {
    sidebar.classList.toggle("expand");
    overlay.style.display = sidebar.classList.contains("expand") ? "block" : "none";
});


// event listener for the overlay or main content area to collapse the sidebar
overlay.addEventListener("click", function () {
    sidebar.classList.remove("expand");
    overlay.style.display = "none";
});

const mainContent = document.querySelector(".main");
mainContent.addEventListener("click", function () {
    if (sidebar.classList.contains("expand")) {
        sidebar.classList.remove("expand");
        overlay.style.display = "none";
    }
});