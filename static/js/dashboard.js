const hamBurger = document.querySelector(".toggle-btn");
const sidebar = document.querySelector("#sidebar");
const overlay = document.querySelector("#overlay");
var filter = document.getElementById('filter-semester')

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

filter.addEventListener("click", function () {
    var selectedFilter = filter.value;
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
                    if (selectedFilter === 'all' || selectedFilter === '') {
                        listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';      
                    } else if(selectedFilter === 'semester1') {
                        if(module.semester === 1){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }
                    } else if(selectedFilter === 'semester2') {
                        if(module.semester === 2){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } else if(selectedFilter === 'semester3') {
                        if(module.semester === 3){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } else if(selectedFilter === 'hauptstudium') {
                        if(module.semester === 45){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } else if(selectedFilter === 'abschluss') {
                        if(module.semester === 0){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } else if(selectedFilter === 'pflichtmodule') {
                        if(module.compulsary === 1){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } else if(selectedFilter === 'wahlpflichtmodule') {
                        if(module.optional === 1){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } else if(selectedFilter === 'wahlpflichtpraktika') {
                        if(module.internship === 1){
                            listHtml += '<li class="col-md-2"><button id="modulButton" type="button" class="btn btn-link module-button custom-size text-truncate" data-bs-toggle="modal" data-bs-target="#moduleModal" data-module="' + module.name + '">' + module.name + '</button></li>';
                        }  
                    } 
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

function fetchOptions(url, containerSelector, is_theoretical) {
    $.ajax({
        url: url,
        type: 'GET',
        success: function (data) {
            console.log(data)
            var optionsSelect = $(containerSelector);
            optionsSelect.empty();
            optionsSelect.append('<option value=""></option>')
            $.each(data.options, function (_, option) {
                optionsSelect.append('<option value="' + option + '">' + option + '</option>');
            });
            var table_info = '';
            var buttonDelAll = '';
            var buttonPDF = '';
            console.log(data.studyplan_module)
            if (data.studyPlan_module.length == 0) {
                table_info += '<tr><th scope="row"></th><td></td><td></td><td></td><td></td><td></td></tr>';
            } else {
                data.studyPlan_module.forEach(function (module) {
                    if(is_theoretical == 1){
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
                    <td id="' + td_id_gradePercent + '" value="' + module.grade_percentage + '"> '+ module.grade_percentage + '</td> \
                    <td> ' + module.passed + ' </td> \
                    <td> ' + module.ects + ' </td> \
                    <td><button id="' + buttonID_edit + '" type="submit" class="btn btn-sm btn-primary" onclick="editRow(event,this,' + is_theoretical + ',' + module.is_ungraded + ' )"><i class="lni lni-pencil"></i></button> \
                    <button id="' + buttonID_delete + '" type="submit" class="btn btn-sm btn-danger" onclick="deleteRow(event,this,' + is_theoretical + ' )" ><i class="lni lni-trash-can"></i></button> \
                    </td></tr>';
                    /*
                    if(module.is_ungraded == 0){
                        table_info += '<button id="' + buttonID_edit + '" type="submit" class="btn btn-sm btn-primary" onclick="editRow(event,this,' + is_theoretical + ' )">Edit</button>';
                    }
                    table_info += ' <button id="' + buttonID_delete + '" type="submit" class="btn btn-sm btn-danger" onclick="deleteRow(event,this,' + is_theoretical + ' )">Delete</button> \
                    </td></tr>';
                    */
                });

                if(data.studyPlan_module.length > 1){
                    buttonDelAll += '<div id="deleteAll" class="col-auto"> \
                    <button class="btn btn-danger" onclick="deleteAllRows(event,' + is_theoretical + ')" >Alle Einträge löschen</button> \
                    </div>';
                }

                          
                // add function in onclick with is_theoretical parameter
                buttonPDF += '<h5>als pdf herunterladen</h5> \
                <button type="submit" class="btn btn-success mx-auto" onclick="downloadPlan(event,' + is_theoretical + ')" id="downloadButton" style="height: 2.5rem;"> \
                <i class="lni lni-download button-icon"></i></button>'; 
            }
            if (is_theoretical==1) {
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
        //.then(response => response.json())
        .then(response => {
            if (response.ok) {
            // Extract and use the token from the response
                return response.json();
            } else if (response.status === 1 || response.status === 0 ||  response.status === 50 ||  response.status === 51 ||  response.status === 52 ||  response.status === 68 ||  response.status === 60 ||  response.status === 57 ||  response.status === 59 ||  response.status === 71 ||  response.status === 500) {
                return response.json().then(data => {
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });
                        
                    }
                    $('#error_table').html(table_info);
                    if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                    } else {
                    document.getElementById('error_button').onclick = showNote;
                    }
                    showError();
                });                
            } else {
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                showError();
            }
        })
        .then(data => {
            if(data && data.message === 'SUCCESSFULL'){
                if (is_theoretical == 1) {
                    $('#noteT').val('');
                    showAddNote();
                } else {
                    $('#noteR').val('');
                    showNote();
                }
            }
        })
        /*
        .then(response => {
            if (response.ok) {
                return response.json();
            } else {
                // Handle the case where the server returns an error
                if (response.status === 400) {
                    alert('Das gleiche Modul im StudyPlan vorhanden!');
                } else if (response.status === 25) {
                    alert('Required Module(s): ');
                } else if(response.status === 60){
                    alert('Select Module or Enter Note');
                } else if(response.status === 50){
                    alert('False Input for Ungraded Module (BE or NBE)');
                } else if(response.status === 51){
                    alert('False Input for graded Module (0-100)');
                } else if(response.status === 52){
                    alert('Non-Numeric Input for graded Module');
                } else {
                    alert('An error occurred. Please try again later.');
                }
                throw new Error('Insert failed'); // Ensure that the Promise is rejected for non-ok responses
            }
        })
        .then(data => {
            if (is_theoretical == 1) {
                showAddNote();
            } else {
                showNote();
            }

        }) */
        .catch(error => {
            console.error('Error:', error);
        });
}

function editRow(event,button,is_theoretical,is_ungraded) {
    event.preventDefault();
    var row = button.parentNode.parentNode;
    var cells = row.cells;
    var update;
    if(is_ungraded==1){
        update = prompt("Gib die neue Note ein:", cells[4].innerText);
    } else {
        update = prompt("Gib die neue Note ein:", cells[3].innerText);
    }

    if (update !== null) {
        if(is_ungraded==1) {
            cells[4].innerText = update;
        } else {
            cells[3].innerText = update;
        }
        
    }
    
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);
    formData.append('is_ungraded', is_ungraded);
    formData.append('module_code', cells[0].innerText);

    if (is_ungraded == 1) {
        formData.append('module_update', cells[4].innerText);
    } else {
        formData.append('module_update', cells[3].innerText);
    }

    fetch('/update_note', {
        method: 'POST',
        body: formData
    })

        .then(response => {
            if (response.ok) {
                return response.json();
            } else if(response.status === 1 || response.status === 2 ||  response.status === 3 ||  response.status === 4 ||  response.status === 50 ||  response.status === 52 ||  response.status === 54){
                return response.json().then(data => {
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });
                        
                    }
                    $('#error_table').html(table_info);
                    if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                    } else {
                    document.getElementById('error_button').onclick = showNote;
                    }
                    showError();
                });    
            } else {
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                showError();
            }
        })
        .then(data => {
            if(data && data.message === 'SUCCESSFULL'){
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
            console.error('Error:', error);
        });


}

function deleteRow(event, button, is_theoretical) {
    event.preventDefault();
    var row = button.parentNode.parentNode; 
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical); 
    formData.append('module_code', row.cells[0].innerText);

    fetch('/delete_note', {
        method: 'POST',
        body: formData
    })
        .then(response => {
            if (response.ok) {
                return response.json();
            } else if(response.status === 50 || response.status === 52 ||  response.status === 54){
                console.log(response.status)
                return response.json().then(data => {
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });
                        
                    }
                    $('#error_table').html(table_info);
                    if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                    } else {
                    document.getElementById('error_button').onclick = showNote;
                    }
                    showError();
                });    
            } else {
                console.log(response.status)
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                showError();
            }
        })
        .then(data => {
            if(data && data.message === 'SUCCESSFULL'){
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

function deleteAllRows(event,is_theoretical) {
    event.preventDefault();
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);

    fetch('/delete_all_note', {
        method: 'POST',
        body: formData
    })
        .then(response => {
            if (response.ok) {
                return response.json();
            } else if(response.status === 500){
                return response.json().then(data => {
                    $('#error_title').text(data.title);
                    $('#error_code').text(data.errorCode);
                    $('#error_message').text(data.error);
                    var table_info = '';
                    if (data.info.length == 0) {
                        table_info += '<tr><td></td></tr>';
                    } else {
                        data.info.forEach(function (module) {
                            table_info += '<tr><td class="error-message"> ' + ' * ' + module + ' </td></tr>';
                        });
                        
                    }
                    $('#error_table').html(table_info);
                    if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                    } else {
                    document.getElementById('error_button').onclick = showNote;
                    }
                    showError();
                });    
            } else {
                $('#error_title').text('Unerwarteter Fehler');
                $('#error_code').text('UNERWARTETER FEHLER');
                $('#error_message').text('unerwarteter Fehler aufgetreten!');
                if(is_theoretical == 1){
                    document.getElementById('error_button').onclick = showAddNote;
                } else {
                    document.getElementById('error_button').onclick = showNote;
                }
                showError();
            }
        })
        .then(data => {
            if(data && data.message === 'SUCCESSFULL'){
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
            console.error('Error:', error);
        });

    /*
    // Clear the tbody content
    $('#noten_th').empty();
    $('#noten_R').empty();


    // Optionally, you can update the average and ECTS values here if needed
    $('#averagePoint_th').empty();
    $('#averagePercent_th').empty();
    $('#ects_th').empty();

    $('#averagePoint_R').empty();
    $('#averagePercent_R').empty();
    $('#ects_R').empty();
    */
}

function downloadPlan(event,is_theoretical){
    event.preventDefault();
    const formData = new FormData();
    formData.append('is_theoretical', is_theoretical);

    fetch('/pdf_export', {
        method: 'POST',
        body: formData
    })

    .then(response => {
        // Check if the response status is OK (200-299)
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        return response.blob();
    })
    .then(blob => {
        const pdfUrl = URL.createObjectURL(blob);

        // Open the PDF in a new tab or window
        window.open(pdfUrl, '_blank');
        /*
        // Create a link element and set its attributes
        const link = document.createElement('a');
        link.href = URL.createObjectURL(blob);
        link.download = 'output.pdf';

        // Append the link to the document and simulate a click to trigger the download
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        */
    })
    .catch(error => {
        console.error('Fetch error:', error);
    });
    /*
        .then(response => {
            if (response.ok) {
                return response.json();
            } else {
                // Handle the case where the server returns an error
                alert('An error occurred. Please try again later.');
                throw new Error('Delete failed'); // Ensure that the Promise is rejected for non-ok responses
            }
        })
        .catch(error => {
            console.error('Error:', error);
        });*/
}

