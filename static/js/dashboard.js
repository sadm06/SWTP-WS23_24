const hamBurger = document.querySelector(".toggle-btn");
const sidebar = document.querySelector("#sidebar");
const overlay = document.querySelector("#overlay");

hamBurger.addEventListener("click", function () {
    sidebar.classList.toggle("expand");
    overlay.style.display = sidebar.classList.contains("expand") ? "block" : "none";
});
