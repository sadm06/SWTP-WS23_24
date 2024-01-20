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
    location.reload();
    document.getElementById('home-section').style.display = 'block';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'none';
}

function showModulkatalog() {

    $(document).ready(function () {
        // Fetch product names
        $.ajax({
            url: '/dashboard/modulkatalog-section',
            type: 'GET',
            success: function (module_list) {
                // Generate list items dynamically
                var listHtml = '';
                module_list.forEach(function (moduleName) {
                    listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + moduleName + '">' + moduleName + '</button></li>';
                });
                $('#moduleList').html(listHtml);

                $('#moduleModal').on('show.bs.modal', function (event) {
                    var button = $(event.relatedTarget); // Button that triggered the modal
                    var moduleName = button.data('module'); // Extract module name from data-module attribute
                    $('#moduleModalLabel').text(moduleName);
                    getModuleInfo(moduleName);
                });
            },
            error: function (error) {
                console.log('Error:', error);
            }
        });
    });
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
    fetchOptions('/dashboard/addnote-section', '#modulenwahl', true);
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'block';
    document.getElementById('note-section').style.display = 'none';
}

function showNote() {
    fetchOptions('/dashboard/note-section', '#modulenwahl2', false);
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'block';
}

function fetchOptions(url, containerSelector, is_thoretical) {
    $.ajax({
        url: url,
        type: 'GET',
        success: function (data) {
            console.log(data)
            var optionsSelect = $(containerSelector);
            optionsSelect.empty();
            $.each(data.options, function (_, option) {
                optionsSelect.append('<option value="' + option + '">' + option + '</option>');
            });
            var table_info = '';
            console.log(data.studyplan_module)
            if (data.studyPlan_module.length == 0) {
                table_info += '<tr><th scope="row"></th><td></td><td></td><td></td><td></td><td></td></tr>';
            } else {
                data.studyPlan_module.forEach(function (module) {
                    table_info += '<tr><th scope="row"> ' + module.modul_code + ' </th> \
                    <td> '+ module.modul_name + ' </td> \
                    <td> '+ module.grade_point + ' </td> \
                    <td> '+ module.grade_percentage + '</td> \
                    <td> '+ module.passed + ' </td> \
                    <td> '+ module.ects + ' </td> \
                    <td> <button class="btn btn-sm btn-primary" onclick="editRow(this)">Edit</button> \
                    <button class="btn btn-sm btn-danger" onclick="deleteRow(this)">Delete</button> \
                    </td></tr>';
                });
            }
            if (is_thoretical) {
                $('#noten_th').html(table_info);
                $('#averagePoint_th').text(data.studyPlan.average_point);
                $('#averagePercent_th').text(data.studyPlan.average_percentage);
                $('#ects_th').text(data.studyPlan.ects);
            } else {
                $('#noten_R').html(table_info);
                $('#averagePoint_R').text(data.studyPlan.average_point);
                $('#averagePercent_R').text(data.studyPlan.average_percentage);
                $('#ects_R').text(data.studyPlan.ects);
            }

        },
        error: function () {
            console.error('Error fetching options from the server.');
        }
    });
}

async function getUrl(url) {
    try {
        var response = await fetch(url);

        if (response.ok) {
            console.log(url);
        } else {
            console.error('Failed to fetch data:', response.statusText);
        }
    } catch (error) {
        console.error('Error during API request:', error);
    }
}


function getModuleInfo(moduleName) {
    // Fetch module information from the server
    $.ajax({
        url: '/get_module_info/' + moduleName,
        type: 'GET',
        success: function (moduleInfo) {
            // Update the modal content
            $('#ects').text(moduleInfo.ects);
            $('#requirements').text(moduleInfo.requirements);
            $('#modulcode').text(moduleInfo.module_code);
            $('#studiengang').text(moduleInfo.course_of_study);
            $('#sws').text(moduleInfo.sws);
            $('#teacher').text(moduleInfo.teacher);

        },
        error: function (error) {
            console.log('Error:', error);
        }
    });
}

function addNote(event, is_theoretical) {
    event.preventDefault();
    is_theoretical = 0;
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);

    if (is_theoretical == 1) {
        formData.append('module_name', document.getElementById('modulenwahl').value);
        formData.append('note', document.getElementById('noteT').value);
    } else {
        formData.append('module_name', document.getElementById('modulenwahl2').value);
        formData.append('note', document.getElementById('noteR').value);
    }


    fetch('/add_note', {
        method: 'POST',
        body: formData
    })
        .then(response => {
            if (response.ok) {
                return response.json();
            } else {
                // Handle the case where the server returns an error
                if (response.status === 400) {
                    alert('Module in StudyPlan!');
                } else if (response.status === 25) {
                    alert('Required Module(s): ');
                } else {
                    alert('An error occurred. Please try again later.');
                }
                throw new Error('Insert failed'); // Ensure that the Promise is rejected for non-ok responses
            }
        })
        .then(data => {
            if(is_theoretical==1){
                showAddNote();
            } else {
                showNote();
            }
            
        })
        .catch(error => {
            console.error('Error:', error);
        });
}

function editRow(button) {
    var row = button.parentNode.parentNode;
    var cells = row.cells;

    var newGrade = prompt("Gib die neue Note ein:", cells[3].innerText);
    if (newGrade !== null) {
        cells[3].innerText = newGrade;
    }
}

function deleteRow(button) {
    var row = button.parentNode.parentNode;
    row.remove();
}

function openProfileModal() {
    $('#profileModal').modal('show');
}

function closeProfileModal() {
    $('#profileModal').modal('hide');
  }
  
/* Function to add new table, WIP
var tableCounter = 1;

function addNewTable() {
    tableCounter++;

    // Create the table structure
    var tableContainer = document.createElement("div");
    tableContainer.className = "card";
    tableContainer.id = "tableContainer1" + tableCounter;

    var cardHeader = document.createElement("div");
    cardHeader.className = "card-header";
    var cardTitle = document.createElement("h5");
    cardTitle.className = "card-title";
    cardTitle.textContent = "hinzugefügte Noten";
    cardHeader.appendChild(cardTitle);

    var cardBody = document.createElement("div");
    cardBody.className = "card-body";

    var table = document.createElement("table");
    table.className = "table";

    var thead = document.createElement("thead");
    var tr = document.createElement("tr");
    var thModuleCode = document.createElement("th");
    thModuleCode.setAttribute("scope", "col");
    thModuleCode.textContent = "Modulcode";
    var thModuleName = document.createElement("th");
    thModuleName.setAttribute("scope", "col");
    thModuleName.textContent = "Modulname";
    var thNote = document.createElement("th");
    thNote.setAttribute("scope", "col");
    thNote.textContent = "Note";
    var thPoints = document.createElement("th");
    thPoints.setAttribute("scope", "col");
    thPoints.textContent = "Punkte";
    var thStatus = document.createElement("th");
    thStatus.setAttribute("scope", "col");
    thStatus.textContent = "Status";
    var thECTS = document.createElement("th");
    thECTS.setAttribute("scope", "col");
    thECTS.textContent = "ECTS";

    tr.appendChild(thModuleCode);
    tr.appendChild(thModuleName);
    tr.appendChild(thNote);
    tr.appendChild(thPoints);
    tr.appendChild(thStatus);
    tr.appendChild(thECTS);
    thead.appendChild(tr);

    var tbodyNoten = document.createElement("tbody");
    tbodyNoten.id = "noten_th";

    var tbodySummary = document.createElement("tbody");
    var trSummary = document.createElement("tr");
    var thSummary = document.createElement("th");
    thSummary.setAttribute("scope", "row");
    var tdSummaryName = document.createElement("td");
    tdSummary.textContent = "Gesamtkonto";
    var tdAveragePoint = document.createElement("td");
    tdAveragePoint.id = "averagePoint_th";
    var tdAveragePercent = document.createElement("td");
    tdAveragePercent.id = "averagePercent_th";
    var tdEmpty = document.createElement("td");
    var tdECTS = document.createElement("td");
    tdECTS.id = "ects_th";

    trSummary.appendChild(thSummary);
    trSummary.appendChild(tdSummaryName);
    trSummary.appendChild(tdAveragePoint);
    trSummary.appendChild(tdAveragePercent);
    trSummary.appendChild(tdEmpty);
    trSummary.appendChild(tdECTS);

    tbodySummary.appendChild(trSummary);

    table.appendChild(thead);
    table.appendChild(tbodyNoten);
    table.appendChild(tbodySummary);
    cardBody.appendChild(table);

    tableContainer.appendChild(cardHeader);
    tableContainer.appendChild(cardBody);

    // Append the new table to the container
    var previousTableContainer = document.getElementById("tableContainer1" + (tableCounter - 1));
    document.body.insertBefore(tableContainer, previousTableContainer.nextSibling);
}
*/