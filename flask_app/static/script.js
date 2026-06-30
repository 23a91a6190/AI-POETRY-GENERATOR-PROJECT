document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const button = document.querySelector("button");

    form.addEventListener("submit", function () {

        button.disabled = true;
        button.innerText = "Generating Poem...";

    });

});


function copyPoem() {

    const poem = document.querySelector(".output pre");

    if (!poem || poem.innerText.trim() === "") {

        alert("No poem available to copy!");

        return;
    }

    navigator.clipboard.writeText(poem.innerText);

    alert("Poem copied successfully!");

}