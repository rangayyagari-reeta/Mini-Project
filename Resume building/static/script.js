// ATS Welcome Message
function showMessage() {
    alert(
        "Welcome to the ATS Resume Screening System!\n\nStart screening resumes and analyze candidate eligibility."
    );
}

// Form Validation
document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function (event) {

            const name = document.querySelector('input[name="name"]');
            const email = document.querySelector('input[name="email"]');
            const skills = document.querySelector('input[name="skills"]');

            if (
                name.value.trim() === "" ||
                email.value.trim() === "" ||
                skills.value.trim() === ""
            ) {
                alert("Please fill all required fields.");
                event.preventDefault();
            }

        });

    }

});