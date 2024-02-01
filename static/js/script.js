function showLoginContainer() {
    //getUrl('/login')
    
    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("loginContainer").style.display = "block";
    document.getElementById("successRegisterContainer").style.display = "none";
}


function showRegisterContainer() {

    //getUrl('/register')

    fetchOptions('/register', '#studieng');

    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("registerContainer").style.display = "block";
}

function showLoginForm() {
    document.getElementById("registerContainer").style.display = "none";
    document.getElementById("loginContainer").style.display = "none";
    document.getElementById("login-register-buttons").style.display = "block";
    document.getElementById("successRegisterContainer").style.display = "none";
}

function showSuccessRegisterContainer() {
    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("registerContainer").style.display = "none";
    document.getElementById("successRegisterContainer").style.display = "block";
}

function togglePasswordVisibility(inputId) {
    const passwordInput = document.getElementById(inputId);
    const icon = passwordInput.nextElementSibling;

    if (passwordInput.type === 'password') {
        passwordInput.type = 'text';
        icon.classList.remove('fa-eye-slash');
        icon.classList.add('fa-eye');
    } else {
        passwordInput.type = 'password';
        icon.classList.remove('fa-eye');
        icon.classList.add('fa-eye-slash');
    }
}

function submitRegistrationForm(event) {
    event.preventDefault();

    /* */
    var email = document.getElementById('email').value;
    var password = document.getElementById('password').value;
    var confirmPassword = document.getElementById('confirmPassword').value;

    // Check if any input is blank
    
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        alert('E-Mail-Adresse ist ungultig.');
    }
    // Check if passwords match
    else if (password !== confirmPassword) {
        alert('Passwörter stimmen nicht überein.');
    }
    // Check if password meets requirements
    else if (password.length < 8) {
        alert('Passwort muss mindestens 8 Zeichen lang sein');
    }
    else if (!/[A-Z]/.test(password)) {
        alert('Passwort muss mindestens einen Großbuchstaben enthalten');
    }
    else if (!/\d/.test(password)) {
        alert('Passwort muss mindestens eine Zahl enthalten');
    }
    else if (!/[!@#$%^&*()_+{}\[\]:;<>,.?~\\/-]/.test(password)) {
        alert('Passwort muss mindestens ein Symbol enthalten');
    }
    else if (password.length > 200) {
        alert('Passwort darf die maximale Länge von 200 Zeichen nicht überschreitet');
    }
    // All checks passed

    else {
        const form = document.getElementById('regForm');
        const formData = new FormData(form);

        fetch('/submit', {
            method: 'POST',
            body: formData
        })
            .then(response => {
                if (response.ok) {
                // Extract and use the token from the response
                    return response.json();
                } else if (response.status === 409 || response.status === 500) {
                    return response.json().then(data => {
                        const encodedData = encodeURIComponent(JSON.stringify({
                            message: data.error,
                            errorCode: data.errorCode,
                            errorTitle: data.title,
                            routing: '/'  // Example routing, modify as needed
                        }));
                        window.location.href = '/error?data=' + encodedData;
                    });
                } else {
                    const defaultError = {
                        message: 'unerwarteter Fehler aufgetreten!',
                        errorCode: 'UNERWARTETER FEHLER',
                        errorTitle: 'Unerwarteter Fehler',
                        routing: '/'  // Example routing, modify as needed
                    };
                    const encodedData = encodeURIComponent(JSON.stringify(defaultError));
                    window.location.href = '/error?message=' + encodedData;
                }
            })
            .then(data => {
                console.log(data);
                if(data && data.message === 'SUCCESSFULL REGISTRATION'){
                    showSuccessRegisterContainer();
                }
                
            })
            .catch(error => {
                console.error('Error:', error);
            });

    }
}

function submitLoginForm(event) {
    event.preventDefault();

    const form = document.getElementById('loginForm');
    const formData = new FormData(form);

    fetch('/login', {
        method: 'POST',
        body: formData
    })
        .then(response => {
            if (response.ok) {
            // Extract and use the token from the response
            return response.json();
            } else if (response.status === 401) {
                return response.json().then(data => {
                const encodedData = encodeURIComponent(JSON.stringify({
                    message: data.error,
                    errorCode: data.errorCode,
                    errorTitle: data.title,
                    routing: '/'  // Example routing, modify as needed
                }));
                window.location.href = '/error?data=' + encodedData;
            });
            } else {
            const defaultError = {
                message: 'unerwarteter Fehler aufgetreten!',
                errorCode: 'UNERWARTETER FEHLER',
                errorTitle: 'Unerwarteter Fehler',
                routing: '/'  // Example routing, modify as needed
            };
            const encodedData = encodeURIComponent(JSON.stringify(defaultError));
            window.location.href = '/error?message=' + encodedData;
            }
        })
        .then(data => {
            if (data.token){
                // Use the token for further actions (e.g., store it in localStorage)
                const token = data.token;

                // Redirect to the dashboard
                window.location.href = `/dashboard?token=${token}`;
            }
        })
        .catch(error => {
            console.error('Error:', error);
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

function fetchOptions(url, containerSelector) {
    $.ajax({
        url: url,
        type: 'GET',
        success: function(data) {
            console.log(data)
            var optionsSelect = $(containerSelector);
            optionsSelect.empty();
            $.each(data.options, function(_, option) {
                optionsSelect.append('<option value="' + option + '">' + option + '</option>');
            });
        },
        error: function() {
            console.error('Error fetching options from the server.');
        }
    });
}

function submitRegistrationForm(event) {
    var form = document.getElementById('regForm');
    var elements = form.elements;

    // Check the validity of each input field
    var isValid = true;
    for (var i = 0; i < elements.length; i++) {
        if (elements[i].checkValidity() === false) {
            isValid = false;
            elements[i].classList.add('error');
        } else {
            elements[i].classList.remove('error');
        }
    }

    // If any field is not valid, prevent form submission
    if (!isValid) {
        event.preventDefault();
    }
}