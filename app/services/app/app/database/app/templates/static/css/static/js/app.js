
const urlInput = document.getElementById("url");
const analyzeBtn = document.getElementById("analyzeBtn");
const statusBox = document.getElementById("status");
const results = document.getElementById("results");
const mediaTitle = document.getElementById("mediaTitle");
const mediaList = document.getElementById("mediaList");

function showStatus(message, isError = false) {
    statusBox.textContent = message;
    statusBox.style.color = isError ? "#fb7185" : "#c4b5fd";
}

function formatSize(bytes) {
    if (!bytes) return "Size unavailable";

    const mb = bytes / (1024 * 1024);

    return mb >= 1
        ? `${mb.toFixed(2)} MB`
        : `${(bytes / 1024).toFixed(0)} KB`;
}

function createElement(tag, className, text) {
    const element = document.createElement(tag);

    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;

    return element;
}

function displayMedia(data) {
    mediaList.replaceChildren();

    mediaTitle.textContent = data.title || "Instagram Media";

    const item = createElement("div", "media-item");

    if (data.thumbnail) {
        const image = createElement("img");

        image.src = data.thumbnail;
        image.alt = "Media thumbnail";
        image.loading = "lazy";

        item.appendChild(image);
    }

    const info = createElement("div", "media-info");

    info.appendChild(
        createElement("strong", "", data.title || "Instagram Media")
    );

    info.appendChild(
        createElement(
            "small",
            "",
            data.uploader
                ? `Uploaded by ${data.uploader}`
                : "Instagram content"
        )
    );

    const formats = (data.formats || []).filter(format =>
        format.format_id &&
        format.has_video &&
        format.has_audio
    );

    const select = createElement("select", "format-select");

    const bestOption = createElement(
        "option",
        "",
        "Best available quality"
    );

    bestOption.value = "";
    select.appendChild(bestOption);

    formats.forEach(format => {
        const height = format.height
            ? `${format.height}p`
            : "Unknown quality";

        const option = createElement(
            "option",
            "",
            `${height} • ${format.ext || "media"} • ${formatSize(format.filesize)}`
        );

        option.value = format.format_id;
        select.appendChild(option);
    });

    info.appendChild(select);

    const downloadBtn = createElement(
        "button",
        "download-btn",
        "Download"
    );

    downloadBtn.type = "button";

    downloadBtn.addEventListener("click", async () => {
        await downloadMedia(select.value);
    });

    item.appendChild(info);
    item.appendChild(downloadBtn);

    mediaList.appendChild(item);
    results.classList.remove("hidden");
}

async function analyzeMedia() {
    const url = urlInput.value.trim();

    if (!url) {
        showStatus("Please paste an Instagram link.", true);
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Checking...";
    results.classList.add("hidden");

    showStatus("Analyzing your Instagram link...");

    try {
        const response = await fetch("/api/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to analyze this link.");
        }

        displayMedia(data);
        showStatus("Media information found successfully.");

    } catch (error) {
        showStatus(error.message, true);

    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Find media →";
    }
}

async function downloadMedia(formatId) {
    const url = urlInput.value.trim();

    showStatus("Preparing your download...");

    try {
        const response = await fetch("/api/download", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                url,
                format_id: formatId || null
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || "Download failed.");
        }

        const blob = await response.blob();
        const objectUrl = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = objectUrl;
        link.download = "InstaPro-download";
        document.body.appendChild(link);
        link.click();
        link.remove();

        URL.revokeObjectURL(objectUrl);

        showStatus("Your download is ready!");

    } catch (error) {
        showStatus(error.message, true);
    }
}

analyzeBtn.addEventListener("click", analyzeMedia);

urlInput.addEventListener("keydown", event => {
    if (event.key === "Enter") {
        analyzeMedia();
    }
});
  
