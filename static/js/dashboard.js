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

// Get the filter element by its id 'filter-semester'
var filter = document.getElementById('filter-semester')

// Add an event listener for the 'change' event (more appropriate for a select element)
filter.addEventListener("click", function () {
    // Get the selected value from the filter element
    var selectedFilter = filter.value;
    // Call the showModulkatalog function with the selected filter value
    showModulkatalog(selectedFilter)
});



function showHome() {
    location.reload();
    document.getElementById('home-section').style.display = 'block';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'none';
    document.getElementById('error-section').style.display = 'none';
}

function showError() {
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'none';
    document.getElementById('error-section').style.display = 'block';
}

function showModulkatalog(selectedFilter) {

    $(document).ready(function () {
        // Fetch product names
        $.ajax({
            url: '/dashboard/modulkatalog-section',
            type: 'GET',
            success: function (filtered_module_list) {
                // Generate list items dynamically
                var listHtml = '';
                filtered_module_list.forEach(function (module) {
                    // Check the selected filter and apply appropriate conditions
                    if (selectedFilter === 'all' || selectedFilter === '') {
                        listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                    } else if (selectedFilter === 'semester1') {
                        if (module.semester === 1) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'semester2') {
                        if (module.semester === 2) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'semester3') {
                        if (module.semester === 3) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'hauptstudium') {
                        if (module.semester === 45) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'abschluss') {
                        if (module.semester === 0) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'pflichtmodule') {
                        if (module.compulsary === 1) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'wahlpflichtmodule') {
                        if (module.optional === 1) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if (selectedFilter === 'wahlpflichtpraktika') {
                        if (module.internship === 1) {
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    }
                });
                $('#moduleList').html(listHtml);
                // Modal event handler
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
    // Set display styles for different sections
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'block';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'none';
    document.getElementById('error-section').style.display = 'none';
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
    fetchOptions('/dashboard/addnote-section', '#modulenwahl', 1);
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'block';
    document.getElementById('note-section').style.display = 'none';
    document.getElementById('error-section').style.display = 'none';
}

function showNote() {
    fetchOptions('/dashboard/note-section', '#modulenwahl2', 0);
    document.getElementById('home-section').style.display = 'none';
    document.getElementById('modulkatalog-section').style.display = 'none';
    document.getElementById('addnote-section').style.display = 'none';
    document.getElementById('note-section').style.display = 'block';
    document.getElementById('error-section').style.display = 'none';
}

// Function to fetch options and study plan data
function fetchOptions(url, containerSelector, is_theoretical) {
    $.ajax({
        url: url,
        type: 'GET',
        success: function (data) {
            // Log the retrieved data
            console.log(data)
            // Clear and populate the options dropdown
            var optionsSelect = $(containerSelector);
            optionsSelect.empty();
            optionsSelect.append('<option value=""></option>')
            $.each(data.options, function (_, option) {
                optionsSelect.append('<option value="' + option + '">' + option + '</option>');
            });
            // Generate HTML for study plan table, delete all button, and PDF download button
            var table_info = '';
            var buttonDelAll = '';
            var buttonPDF = '';
            console.log(data.studyplan_module)
            if (data.studyPlan_module.length == 0) {
                // Display an empty row if there are no study plan modules
                table_info += '<tr><th scope="row"></th><td></td><td></td><td></td><td></td><td></td></tr>';
            } else {
                // Loop through study plan modules and generate HTML for each row
                data.studyPlan_module.forEach(function (module) {
                    if (is_theoretical == 1) {
                        buttonID_edit = "editTH";
                        buttonID_delete = "deleteTH";
                        th_id_modulCode = "mCodeTH"
                        td_id_gradePercent = "gPercentTH"
                    } else {
                        buttonID_edit = "editR";
                        buttonID_delete = "deleteR";
                        th_id_modulCode = "mCodeR"
                        td_id_gradePercent = "gPercentR"
                    }
                    table_info += '<tr><th scope="row" id="' + th_id_modulCode + '" value="' + module.modul_code + '"> ' + module.modul_code + ' </th> \
                    <td> '+ module.modul_name + ' </td> \
                    <td> '+ module.grade_point + ' </td> \
                    <td id="' + td_id_gradePercent + '" value="' + module.grade_percentage + '"> ' + module.grade_percentage + '</td> \
                    <td> ' + module.passed + ' </td> \
                    <td> ' + module.ects + ' </td> \
                    <td><button id="' + buttonID_edit + '" type="submit" class="btn btn-sm btn-primary" onclick="editRow(event,this,' + is_theoretical + ',' + module.is_ungraded + ' )"><i class="lni lni-pencil"></i></button> \
                    <button id="' + buttonID_delete + '" type="submit" class="btn btn-sm btn-danger" onclick="deleteRow(event,this,' + is_theoretical + ' )" ><i class="lni lni-trash-can"></i></button> \
                    </td></tr>';
                });
                // Display 'Delete All' button if there's more than one study plan module
                if (data.studyPlan_module.length > 1) {
                    buttonDelAll += '<div id="deleteAll" class="col-auto"> \
                    <button class="btn btn-danger" onclick="deleteAllRows(event,' + is_theoretical + ')" >Alle Einträge löschen</button> \
                    </div>';
                }

                // Display PDF download button
                buttonPDF += '<h5>als pdf herunterladen</h5> \
                <button type="submit" class="btn btn-success mx-auto" onclick="downloadPlan(event,' + is_theoretical + ')" id="downloadButton" style="height: 2.5rem;"> \
                <i class="lni lni-download button-icon"></i></button>';
            }
            // Update HTML elements with the generated content
            if (is_theoretical == 1) {
                $('#noten_th').html(table_info);
                $('#pdfTH').html(buttonPDF);
                $('#deleteAllTH').html(buttonDelAll);
                $('#averagePoint_th').text(data.studyPlan.average_point);
                $('#averagePercent_th').text(data.studyPlan.average_percentage);
                $('#ects_th').text(data.studyPlan.ects);
            } else {
                $('#noten_R').html(table_info);
                $('#pdfR').html(buttonPDF);
                $('#deleteAllR').html(buttonDelAll);
                $('#averagePoint_R').text(data.studyPlan.average_point);
                $('#averagePercent_R').text(data.studyPlan.average_percentage);
                $('#ects_R').text(data.studyPlan.ects);
            }

        },
        error: function () {
            // Log an error message if fetching data fails
            console.error('Error fetching options from the server.');
        }
    });
}

// Asynchronous function to fetch data from a given URL
async function getUrl(url) {
    try {
        // Use the Fetch API to make an asynchronous request
        var response = await fetch(url);

        // Check if the response is okay
        if (response.ok) {
            console.log(url);
        } else {
            console.error('Failed to fetch data:', response.statusText);
        }
    } catch (error) {
        console.error('Error during API request:', error);
    }
}

// Function to fetch module information from the server and update modal content
function getModuleInfo(moduleName) {
    // Make an AJAX request to the server to get module information
    $.ajax({
        // The URL endpoint to retrieve module information for a given module name
        url: '/get_module_info/' + moduleName,
        type: 'GET',
        success: function (moduleInfo) {
            // Update modal content with the retrieved module information
            $('#ects').text(moduleInfo.ects); // Display ECTS credits
            $('#requirements').text(moduleInfo.requirements); // Display module requirements
            $('#modulcode').text(moduleInfo.module_code); // Display module code
            $('#studiengang').text(moduleInfo.course_of_study); // Display course of study
            $('#sws').text(moduleInfo.sws); // Display Semesterwochenstunden (SWS)
            $('#teacher').text(moduleInfo.teacher); // Display teacher information

        },
        error: function (error) {
            // Log an error message to the console if there's an issue with the AJAX request
            console.log('Error:', error);
        }
    });
}

// Function to add a note for a theoretical or practical module
function addNote(event, is_theoretical) {
    // Prevent the default form submission behavior
    event.preventDefault();

    // Create a new FormData object to handle form data
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);

    // Append module_name and note based on whether it's a theoretical or practical module
    if (is_theoretical == 1) {
        formData.append('module_name', document.getElementById('modulenwahl').value);
        formData.append('note', document.getElementById('noteT').value);
    } else {
        formData.append('module_name', document.getElementById('modulenwahl2').value);
        formData.append('note', document.getElementById('noteR').value);
    }

    // Make a POST request to the server to add the note
    fetch('/add_note', {
        method: 'POST',
        body: formData
    })
        //.then(response => response.json())
        .then(response => {
            if (response.ok) {
                // If the response is okay, parse the JSON data
                return response.json();
            } else if (response.status === 1 || response.status === 0 || response.status === 50 || response.status === 51 || response.status === 52 || response.status === 68 || response.status === 60 || response.status === 57 || response.status === 59 || response.status === 71 || response.status === 500) {
                // If there is a specific error status code, handle it accordingly
                return response.json().then(data => {
                    // Update error modal with error details
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    // Generate error information table if available
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });

                    }
                    $('#error_table').html(table_info);
                    if (is_theoretical == 1) {
                        document.getElementById('error_button').onclick = showAddNote;
                    } else {
                        document.getElementById('error_button').onclick = showNote;
                    }
                    // Show the error modal
                    showError();
                });
            } else {
                // Handle unexpected errors
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                // Set the appropriate button action based on whether it's a theoretical or practical module
                if (is_theoretical == 1) {
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                // Show the error modal
                showError();
            }
        })
        .then(data => {
            // If the data contains a success message, clear the note input and update the UI accordingly
            if (data && data.message === 'SUCCESSFULL') {
                if (is_theoretical == 1) {
                    $('#noteT').val('');
                    showAddNote();
                } else {
                    $('#noteR').val('');
                    showNote();
                }
            }
        })
        .catch(error => {
            // Log an error message to the console if there's an issue with the fetch operation
            console.error('Error:', error);
        });
}

// Function to edit a row in the table (update module grade) based on user input
function editRow(event, button, is_theoretical, is_ungraded) {
    // Prevent the default form submission behavior
    event.preventDefault();
    // Get the parent row and its cells
    var row = button.parentNode.parentNode;
    var cells = row.cells;
    // Prompt the user to input a new grade
    var update;
    if (is_ungraded == 1) {
        // For ungraded modules, prompt for the new grade in the 5th cell
        update = prompt("Gib die neue Note ein:", cells[4].innerText);
    } else {
        // For graded modules, prompt for the new grade in the 4th cell
        update = prompt("Gib die neue Note ein:", cells[3].innerText);
    }
    // Update the cell with the new grade if the user provides input
    if (update !== null) {
        if (is_ungraded == 1) {
            cells[4].innerText = update;
        } else {
            cells[3].innerText = update;
        }

    }
    // Create a FormData object to handle form data
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);
    formData.append('is_ungraded', is_ungraded);
    formData.append('module_code', cells[0].innerText);

    // Append the updated module grade based on whether it's an ungraded or graded module
    if (is_ungraded == 1) {
        formData.append('module_update', cells[4].innerText);
    } else {
        formData.append('module_update', cells[3].innerText);
    }

    // Make a POST request to the server to update the module grade
    fetch('/update_note', {
        method: 'POST',
        body: formData
    })

        .then(response => {
            // Handle different response scenarios
            if (response.ok) {
                return response.json();
            } else if (response.status === 1 || response.status === 2 || response.status === 3 || response.status === 4 || response.status === 50 || response.status === 52 || response.status === 54) {
                // If there is a specific error status code, handle it accordingly
                return response.json().then(data => {
                    // Update error modal with error details
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    // Generate error information table if available
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });

                    }
                    $('#error_table').html(table_info);

                    // Set the appropriate button action based on whether it's a theoretical or practical module
                    if (is_theoretical == 1) {
                        document.getElementById('error_button').onclick = showAddNote;
                    } else {
                        document.getElementById('error_button').onclick = showNote;
                    }
                    // Show the error modal
                    showError();
                });
            } else {
                // Handle unexpected errors
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');

                // Set the appropriate button action based on whether it's a theoretical or practical module
                if (is_theoretical == 1) {
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                // Show the error modal
                showError();
            }
        })
        .then(data => {
            // If the data contains a success message, clear the note input and update the UI accordingly
            if (data && data.message === 'SUCCESSFULL') {
                if (is_theoretical == 1) {
                    $('#noteT').val('');
                    showAddNote();
                } else {
                    $('#noteR').val('');
                    showNote();
                }
            }
        })
        .catch(error => {
            // Log an error message to the console if there's an issue with the fetch operation
            console.error('Error:', error);
        });


}

// Function to delete a row (remove module) from the table
function deleteRow(event, button, is_theoretical) {
    // Prevent the default form submission behavior
    event.preventDefault();

    // Get the parent row and its cells
    var row = button.parentNode.parentNode;
    // Create a FormData object to handle form data 
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);
    formData.append('module_code', row.cells[0].innerText);

    // Make a POST request to the server to delete the module
    fetch('/delete_note', {
        method: 'POST',
        body: formData
    })
        .then(response => {
            // Handle different response scenarios
            if (response.ok) {
                return response.json();
            } else if (response.status === 50 || response.status === 52 || response.status === 54) {
                // If there is a specific error status code, handle it accordingly
                return response.json().then(data => {
                    // Update error modal with error details
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    // Generate error information table if available
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });

                    }
                    $('#error_table').html(table_info);
                    // Set the appropriate button action based on whether it's a theoretical or practical module
                    if (is_theoretical == 1) {
                        document.getElementById('error_button').onclick = showAddNote;
                    } else {
                        document.getElementById('error_button').onclick = showNote;
                    }
                    // Show the error modal
                    showError();
                });
            } else {
                // Handle unexpected errors
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                // Set the appropriate button action based on whether it's a theoretical or practical module
                if (is_theoretical == 1) {
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                // Show the error modal
                showError();
            }
        })
        .then(data => {
            // If the data contains a success message, clear the note input and update the UI accordingly
            if (data && data.message === 'SUCCESSFULL') {
                if (is_theoretical == 1) {
                    $('#noteT').val('');
                    showAddNote();
                } else {
                    $('#noteR').val('');
                    showNote();
                }
            }
        })
        .catch(error => {
            // Log an error message to the console if there's an issue with the fetch operation
            console.error('Error:', error);
        });

}

function openProfileModal() {

    $.ajax({
        url: '/get_user_info',
        type: 'GET',
        success: function (userInfo) {
            // Update the modal content
            document.getElementById('profileName').placeholder = userInfo.name;
            document.getElementById('profileVorname').placeholder = userInfo.first_name;
            document.getElementById('profileCourse').placeholder = userInfo.course_of_study;
            document.getElementById('profileGender').placeholder = userInfo.gender;
        },
        error: function (error) {
            console.log('Error:', error);
        }
    });

    $('#profileModal').modal('show');
}

function closeProfileModal() {
    $('#profileModal').modal('hide');
}

// Function to delete all rows (remove all modules) from the table
function deleteAllRows(event, is_theoretical) {
    // Prevent the default form submission behavior
    event.preventDefault();

    // Create a FormData object to handle form data
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);

    // Make a POST request to the server to delete all modules
    fetch('/delete_all_note', {
        method: 'POST',
        body: formData
    })
        .then(response => {
            // Handle different response scenarios
            if (response.ok) {
                return response.json();
            } else if (response.status === 500) {
                // If there is a specific error status code, handle it accordingly
                return response.json().then(data => {
                    // Update error modal with error details
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    // Generate error information table if available
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });

                    }
                    $('#error_table').html(table_info);
                    // Set the appropriate button action based on whether it's a theoretical or practical module
                    if (is_theoretical == 1) {
                        document.getElementById('error_button').onclick = showAddNote;
                    } else {
                        document.getElementById('error_button').onclick = showNote;
                    }
                    // Show the error modal
                    showError();
                });
            } else {
                // Handle unexpected errors
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                // Set the appropriate button action based on whether it's a theoretical or practical module
                if (is_theoretical == 1) {
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                // Show the error modal
                showError();
            }
        })
        .then(data => {
            // If the data contains a success message, clear the note input and update the UI accordingly
            if (data && data.message === 'SUCCESSFULL') {
                if (is_theoretical == 1) {
                    $('#noteT').val('');
                    showAddNote();
                } else {
                    $('#noteR').val('');
                    showNote();
                }
            }
        })
        .catch(error => {
            // Log an error message to the console if there's an issue with the fetch operation
            console.error('Error:', error);
        });

}

// Function to download a study plan as a PDF
function downloadPlan(event, is_theoretical) {
    // Prevent the default form submission behavior
    event.preventDefault();
    // Create a FormData object to handle form data
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);

    // Make a POST request to the server to generate and export the study plan as a PDF
    fetch('/pdf_export', {
        method: 'POST',
        body: formData
    })

        .then(response => {
            // Check if the response status is OK (200-299)
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }
            // Extract the response as a blob (binary large object)
            return response.blob();
        })
        .then(blob => {
            // Create a URL for the blob to be opened in a new tab or window
            const pdfUrl = URL.createObjectURL(blob);

            // Open the PDF in a new tab or window
            window.open(pdfUrl, '_blank');
        })
        .catch(error => {
            // Log an error message to the console if there's an issue with the fetch operation
            console.error('Fetch error:', error);
        });
}

// Initialize Bootstrap popover
var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'))
var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
  return new bootstrap.Popover(popoverTriggerEl)
})