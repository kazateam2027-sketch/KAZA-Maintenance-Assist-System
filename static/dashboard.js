
document.addEventListener("DOMContentLoaded", function () {

    // Sidebar Navigation Active State
    const navLinks = document.querySelectorAll(".nav-link");

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            navLinks.forEach(function (item) {
                item.classList.remove("active");
            });

            this.classList.add("active");

        });

    });


    // Dashboard Welcome Message
    console.log("KAZA Team Dashboard Loaded Successfully");


    // System Status
    console.log("Maintenance Assist System: ONLINE");

});
