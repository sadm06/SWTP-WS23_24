function showLoginContainer() {

    getUrl('/login')

    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("loginContainer").style.display = "block";
}

function showRegisterContainer() {

    getUrl('/register')

    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("registerContainer").style.display = "block";
}

function showLoginForm() {
    document.getElementById("registerContainer").style.display = "none";
    document.getElementById("loginContainer").style.display = "none";
    document.getElementById("login-register-buttons").style.display = "block";
}

function submitRegistrationForm(event) {
    event.preventDefault();

    var username = document.getElementById('username').value;
    var email = document.getElementById('email').value;
    var password = document.getElementById('password').value;
    var confirmPassword = document.getElementById('confirmPassword').value;

    // Check if any input is blank
    if (username === '' || email === '' || password === '' || confirmPassword === '') {
        alert('Bitte füllen Sie vor dem Absenden alle Felder aus.');
    }
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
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
        document.querySelector('form').submit();
    }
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
