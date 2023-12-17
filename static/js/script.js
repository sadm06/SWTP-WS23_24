function showLoginContainer() {

    getUrl('/to_login')

    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("loginContainer").style.display = "block";
}

function showRegisterContainer() {
    
    getUrl('/to_register')

    document.getElementById("login-register-buttons").style.display = "none";
    document.getElementById("registerContainer").style.display = "block";
}

function showLoginForm() {
    document.getElementById("registerContainer").style.display = "none";
    document.getElementById("loginContainer").style.display = "none";
    document.getElementById("login-register-buttons").style.display = "block";
}

function submitRegistrationForm(event) {
    //event.preventDefault();

    var username = document.getElementById('username').value;
    var email = document.getElementById('email').value;
    var password = document.getElementById('password').value;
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
