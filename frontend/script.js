let currentImageBlob = null;
let currentImageFile = null;

// Upload area drag and drop
const uploadArea = document.getElementById("uploadArea");
const imageInput = document.getElementById("imageInput");
const status = document.getElementById("status");
const previewSection = document.getElementById("previewSection");
const uploadBtn = document.getElementById("uploadBtn");
const downloadBtn = document.getElementById("downloadBtn");
const newImageBtn = document.getElementById("newImageBtn");

uploadArea.addEventListener("click", () => imageInput.click());

uploadArea.addEventListener("dragover", (e) => {
    e.preventDefault();
    uploadArea.classList.add("dragover");
});

uploadArea.addEventListener("dragleave", () => {
    uploadArea.classList.remove("dragover");
});

uploadArea.addEventListener("drop", (e) => {
    e.preventDefault();
    uploadArea.classList.remove("dragover");
    
    if (e.dataTransfer.files.length) {
        imageInput.files = e.dataTransfer.files;
        handleImageSelect();
    }
});

imageInput.addEventListener("change", handleImageSelect);

function handleImageSelect() {
    if (!imageInput.files.length) return;
    
    const file = imageInput.files[0];
    currentImageFile = file;
    
    // Validate file type
    if (!file.type.startsWith("image/")) {
        setStatus("Please select a valid image file", true);
        return;
    }
    
    // Show preview of low-res image
    const reader = new FileReader();
    reader.onload = (e) => {
        const lowResImage = document.getElementById("lowResImage");
        lowResImage.src = e.target.result;
        previewSection.classList.remove("hidden");
        uploadArea.style.display = "none";
        downloadBtn.classList.add("hidden");
        newImageBtn.classList.add("hidden");
        uploadBtn.classList.remove("hidden");
        setStatus("");
    };
    reader.readAsDataURL(file);
}

function triggerUpload() {
    if (!imageInput.files.length) {
        setStatus("Please select an image", true);
        return;
    }

    const formData = new FormData();
    formData.append("image", imageInput.files[0]);

    setStatus("✨ Processing your image...", false);
    uploadBtn.disabled = true;

    fetch("http://127.0.0.1:5000/upscale", {
        method: "POST",
        body: formData
    })
    .then(res => {
        if (!res.ok) throw new Error("Upload failed");
        return res.blob();
    })
    .then(blob => {
        currentImageBlob = blob;
        const url = window.URL.createObjectURL(blob);
        const highResImage = document.getElementById("highResImage");
        highResImage.src = url;
        setStatus("✓ Enhancement complete! Ready to download.", false);
        uploadBtn.classList.add("hidden");
        downloadBtn.classList.remove("hidden");
        newImageBtn.classList.remove("hidden");
        uploadBtn.disabled = false;
    })
    .catch(err => {
        setStatus("Error processing image. Please try again.", true);
        uploadBtn.disabled = false;
        console.error(err);
    });
}

function downloadImage() {
    if (!currentImageBlob) {
        setStatus("No enhanced image to download", true);
        return;
    }

    const url = window.URL.createObjectURL(currentImageBlob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "super_resolved_enhanced.png";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

function resetUpload() {
    imageInput.value = "";
    currentImageBlob = null;
    currentImageFile = null;
    previewSection.classList.add("hidden");
    uploadArea.style.display = "block";
    uploadArea.classList.remove("dragover");
    uploadBtn.classList.add("hidden");
    downloadBtn.classList.add("hidden");
    newImageBtn.classList.add("hidden");
    setStatus("");
}

function setStatus(message, isError = false) {
    status.innerText = message;
    status.className = "status-message";
    if (isError) {
        status.classList.add("error");
    } else if (message.includes("Processing")) {
        status.classList.add("processing");
    }
}
