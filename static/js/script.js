const fileInput = document.getElementById("fileInput");
const fileName = document.getElementById("filename");

fileInput.addEventListener("change", function () {

    if (this.files.length > 0) {
        fileName.textContent = "📄 " + this.files[0].name;
    } else {
        fileName.textContent = "No file selected";
    }

});

/* ==========================
SHOW LOADING
========================== */

const uploadForm = document.getElementById("uploadForm");

if(uploadForm){

uploadForm.addEventListener("submit",function(){

document.getElementById("loading-screen").style.display="flex";

});

}