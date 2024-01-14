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

function showHome() {
    document.getElementById('home-section').style.display = 'block';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'none';
}

function showModulkatalog() {
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'block';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'none';
}

function searchModules() {
    // Get input value and convert to lowercase for case-insensitive search
    const searchTerm = document.getElementById('searchInput').value.toLowerCase();
    const moduleList = document.getElementById('moduleList').getElementsByTagName('li');

    // Loop through the list items and hide/show based on search term
    for (let i = 0; i < moduleList.length; i++) {
        const moduleButton = moduleList[i].getElementsByTagName('button')[0];
        const moduleName = moduleButton.textContent.toLowerCase();

        if (moduleName.includes(searchTerm)) {
            moduleList[i].style.display = 'block';
        } else {
            moduleList[i].style.display = 'none';
        }
    }
}

function showAddNote() {
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'block';
    document.getElementById('note-section').style.display = 'none';
}

function showNote() {
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'block';

}