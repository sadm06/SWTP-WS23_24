function showLoginContainer() {

    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("loginContainer").style.display = "block";
    document.getElementById("successRegisterContainer").style.display = "none";
}


function showRegisterContainer() {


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

let state = false;
let password = document.getElementById("password");
let passwordStrength = document.getElementById("password-strength");
let lowUpperCase = document.querySelector(".low-upper-case i");
let number = document.querySelector(".one-number i");
let specialChar = document.querySelector(".one-special-char i");
let eightChar = document.querySelector(".eight-character i");

password.addEventListener("keyup", function () {
    let pass = document.getElementById("password").value;
    checkStrength(pass);
});

function checkStrength(password) {
    let strength = 0;

    //If password contains both lower and uppercase characters
    if (password.match(/([a-z].*[A-Z])|([A-Z].*[a-z])/)) {
        strength += 1;
        lowUpperCase.classList.remove('fa-circle');
        lowUpperCase.classList.add('fa-check');
    } else {
        lowUpperCase.classList.add('fa-circle');
        lowUpperCase.classList.remove('fa-check');
    }
    //If it has numbers and characters
    if (password.match(/([0-9])/)) {
        strength += 1;
        number.classList.remove('fa-circle');
        number.classList.add('fa-check');
    } else {
        number.classList.add('fa-circle');
        number.classList.remove('fa-check');
    }
    //If it has one special character
    if (password.match(/([!,%,&,@,#,$,^,*,?,_,~])/)) {
        strength += 1;
        specialChar.classList.remove('fa-circle');
        specialChar.classList.add('fa-check');
    } else {
        specialChar.classList.add('fa-circle');
        specialChar.classList.remove('fa-check');
    }
    //If password is greater than 7
    if (password.length > 7) {
        strength += 1;
        eightChar.classList.remove('fa-circle');
        eightChar.classList.add('fa-check');
    } else {
        eightChar.classList.add('fa-circle');
        eightChar.classList.remove('fa-check');
    }

    // If value is less than 2
    if (strength < 2) {
        passwordStrength.classList.remove('progress-bar-warning');
        passwordStrength.classList.remove('progress-bar-success');
        passwordStrength.classList.add('progress-bar-danger');
        passwordStrength.style = 'width: 10%';
    } else if (strength == 3) {
        passwordStrength.classList.remove('progress-bar-success');
        passwordStrength.classList.remove('progress-bar-danger');
        passwordStrength.classList.add('progress-bar-warning');
        passwordStrength.style = 'width: 60%';
    } else if (strength == 4) {
        passwordStrength.classList.remove('progress-bar-warning');
        passwordStrength.classList.remove('progress-bar-danger');
        passwordStrength.classList.add('progress-bar-success');
        passwordStrength.style = 'width: 100%';
        document.getElementById('passwordError').innerHTML = '';

    }

    if (strength < 4) {
        document.getElementById('passwordError').innerHTML = 'Passwort ist zu schwach. Bitte stärkeres Passwort verwenden.';
        return;
    }
}

// Function to submit the registration form
function submitRegistrationForm(event) {
    // Prevent the default form submission behavior
    event.preventDefault();

    // Get the form and its elements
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
        return;
    }

    // Continue with password-specific checks and form submission
    var password = document.getElementById('password').value;
    var confirmPassword = document.getElementById('confirmPassword').value;

    // Check if passwords match
    if (password !== confirmPassword) {
        document.getElementById('passwordNotSame').innerHTML = 'Passwörter stimmen nicht überein.';
        return;
    }

    // All checks passed, proceed with form submission
    const formData = new FormData(form);

    // Make a POST request to the server to submit the registration form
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
            if (data && data.message === 'SUCCESSFULL REGISTRATION') {
                showSuccessRegisterContainer();
            }
        })
        .catch(error => {
            console.error('Error:', error);
        });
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
            if (data.token) {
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
        success: function (data) {
            console.log(data)
            var optionsSelect = $(containerSelector);
            optionsSelect.empty();
            optionsSelect.append('<option value="" disabled selected hidden></option>');
            $.each(data.options, function (_, option) {
                optionsSelect.append('<option value="' + option + '">' + option + '</option>');
            });
        },
        error: function () {
            console.error('Error fetching options from the server.');
        }
    });
}