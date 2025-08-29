document.addEventListener("DOMContentLoaded", function () {
    const userData = JSON.parse(localStorage.getItem("user_data"));

    if (userData && userData.array_items) {
        //initializePagination(userData.array_items);
        const mess = document.getElementById("welcome-message")
        mess.textContent = `Welcome, ${userData.full_name}`;
        mess.addEventListener("click",function () {
            window.location.href = "/";
        })
    } else {
        document.getElementById("error_msg").textContent = "No data available.";
    }
});