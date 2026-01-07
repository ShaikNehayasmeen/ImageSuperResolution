function uploadImage() {
    const input = document.getElementById("imageInput");
    const status = document.getElementById("status");

    if (!input.files.length) {
        alert("Please select an image");
        return;
    }

    const formData = new FormData();
    formData.append("image", input.files[0]);

    status.innerText = "Processing...";

    fetch("http://127.0.0.1:5000/upscale", {
        method: "POST",
        body: formData
    })
    .then(res => res.blob())
    .then(blob => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "super_resolved.png";
        a.click();
        status.innerText = "Download ready!";
    });
}
