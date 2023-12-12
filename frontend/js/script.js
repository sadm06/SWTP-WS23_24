function showLoginContainer() {
    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("loginContainer").style.display = "block";
}

function showRegisterContainer() {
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

    var username = document.getElementById('inputUsername').value;
    var email = document.getElementById('inputEmail').value;
    var password = document.getElementById('inputPassword').value;
    var confirmPassword = document.getElementById('confirmPassword').value;

    if (password !== confirmPassword) {
        alert('Password and Confirm Password must match.');
        return;
    }

    // Logic goes here
    console.log('Username:', username);
    console.log('Password:', password);
    console.log('Email:', email);

    document.getElementById('registrationForm').reset();
}