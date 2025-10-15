// Check if user is logged in
function checkAuth() {
    const isLoggedIn = localStorage.getItem('medmind_logged_in');
    if (isLoggedIn === 'true') {
        return true;
    }
    return false;
}

// Redirect to login if not authenticated
function requireAuth() {
    if (!checkAuth()) {
        window.location.href = 'login.html';
        return false;
    }
    return true;
}

// Logout function
function logout() {
    localStorage.removeItem('medmind_logged_in');
    localStorage.removeItem('medmind_user_email');
    localStorage.removeItem('medmind_user_name');
    window.location.href = 'index.html';
}
