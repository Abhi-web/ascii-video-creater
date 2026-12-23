const form = document.getElementById("form");
const input = document.getElementById("video");
const drop = document.getElementById("drop");
const dropEmpty = document.getElementById("drop-empty");
const nameEl = document.getElementById("name");
const formatText = document.getElementById("format-text");
const limitHint = document.getElementById("limit-hint");
const changeLabel = document.getElementById("change-label");
const fileReady = document.getElementById("file-ready");
const srcPreview = document.getElementById("src-preview");
const imgPreview = document.getElementById("img-preview");
const fileNameEl = document.getElementById("file-name");
const fileInfoEl = document.getElementById("file-info");
const clearFileBtn = document.getElementById("clear-file");
const kindTabs = document.querySelectorAll(".kind-tab");
const detailGroup = document.getElementById("detail-group");
const btn = document.getElementById("btn");
const btnLabel = btn.querySelector(".btn-label");
const progress = document.getElementById("progress");
const statusText = document.getElementById("status");
const result = document.getElementById("result");
const resultHeading = document.getElementById("result-heading");
const resultBadge = document.getElementById("result-badge");
const player = document.getElementById("player");
const resultImg = document.getElementById("result-img");
const downloadLink = document.getElementById("download");
const downloadLabel = document.getElementById("download-label");
const copyTxtBtn = document.getElementById("copy-txt");
const downloadTxtLink = document.getElementById("download-txt");
const resetBtn = document.getElementById("reset-btn");

const IMAGE_EXTS = new Set([".jpg", ".jpeg", ".png", ".webp"]);
let currentKind = "video";
let previewUrl = null;
let timerId = null;
let currentTextUrl = null;

function formatSize(bytes) {
  return bytes < 1024 * 1024
    ? `${(bytes / 1024).toFixed(0)} KB`
    : `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function getExt(filename) {
  const dot = filename.lastIndexOf(".");
  return dot >= 0 ? filename.slice(dot).toLowerCase() : "";
}

function setStatus(message, isError = false) {
  statusText.hidden = !message;
  statusText.className = isError ? "status error" : "status";
  statusText.textContent = message;
}

function setKind(kind, clearSelected = false) {
  currentKind = kind;
  kindTabs.forEach(tab => {
    const active = tab.dataset.kind === kind;
    tab.classList.toggle("active", active);
    tab.setAttribute("aria-selected", String(active));
  });

  if (kind === "image") {
    nameEl.textContent = "Drop your photo here";
    formatText.textContent = "JPG • JPEG • PNG • WEBP";
    limitHint.textContent = "Crisp HD PNG portrait + copyable ASCII text";
    changeLabel.textContent = "Change photo";
    detailGroup.hidden = false;
    if (!btn.classList.contains("loading")) {
      btnLabel.textContent = "Create ASCII Portrait";
    }
  } else {
    nameEl.textContent = "Drop your video here";
    formatText.textContent = "MP4 • MOV • AVI • MKV • WEBM";
    limitHint.textContent = "Max 30 sec • 50 MB • Audio preserved";
    changeLabel.textContent = "Change video";
    detailGroup.hidden = true;
    if (!btn.classList.contains("loading")) {
      btnLabel.textContent = "Convert to ASCII";
    }
  }

  if (clearSelected) {
    input.value = "";
    result.hidden = true;
    player.pause();
    player.removeAttribute("src");
    player.load();
    resultImg.removeAttribute("src");
    setStatus("");
    showFile();
  }
}

function clearPreviewUrl() {
  if (previewUrl) {
    URL.revokeObjectURL(previewUrl);
    previewUrl = null;
  }
  srcPreview.removeAttribute("src");
  srcPreview.load();
  srcPreview.hidden = true;
  imgPreview.removeAttribute("src");
  imgPreview.hidden = true;
}

function showFile() {
  const file = input.files[0];
  clearPreviewUrl();

  if (!file) {
    drop.classList.remove("has-file");
    dropEmpty.hidden = false;
    fileReady.hidden = true;
    btn.disabled = true;
    return;
  }

  const isImage = IMAGE_EXTS.has(getExt(file.name)) || file.type.startsWith("image/");
  setKind(isImage ? "image" : "video", false);

  drop.classList.add("has-file");
  dropEmpty.hidden = true;
  fileReady.hidden = false;
  fileNameEl.textContent = file.name;
  fileInfoEl.textContent = formatSize(file.size);
  btn.disabled = false;
  setStatus("");

  previewUrl = URL.createObjectURL(file);
  if (isImage) {
    imgPreview.hidden = false;
    imgPreview.src = previewUrl;
    imgPreview.onload = () => {
      if (imgPreview.naturalWidth > 0) {
        fileInfoEl.textContent = `${formatSize(file.size)} · ${imgPreview.naturalWidth}×${imgPreview.naturalHeight}`;
      }
    };
  } else {
    srcPreview.hidden = false;
    srcPreview.src = previewUrl;
    srcPreview.onloadedmetadata = () => {
      const secs = srcPreview.duration;
      if (Number.isFinite(secs) && secs > 0) {
        fileInfoEl.textContent = `${formatSize(file.size)} · ${secs.toFixed(1)}s`;
        if (secs > 30) {
          setStatus("Ye video 30 second se bada hai — chhota video choose karo.", true);
        }
      }
    };
  }
}

function resetAll() {
  input.value = "";
  result.hidden = true;
  player.pause();
  player.removeAttribute("src");
  player.load();
  resultImg.removeAttribute("src");
  currentTextUrl = null;
  setStatus("");
  showFile();
}

kindTabs.forEach(tab => {
  tab.addEventListener("click", () => {
    if (tab.dataset.kind !== currentKind) {
      setKind(tab.dataset.kind, true);
    }
  });
});

input.addEventListener("change", showFile);

clearFileBtn.addEventListener("click", e => {
  e.preventDefault();
  e.stopPropagation();
  input.value = "";
  showFile();
});

resetBtn.addEventListener("click", resetAll);

copyTxtBtn.addEventListener("click", async () => {
  if (!currentTextUrl) return;
  try {
    const res = await fetch(currentTextUrl);
    const text = await res.text();
    await navigator.clipboard.writeText(text);
    const old = copyTxtBtn.textContent;
    copyTxtBtn.textContent = "Copied!";
    setTimeout(() => { copyTxtBtn.textContent = old; }, 1600);
  } catch {
    setStatus("Text copy nahi ho paya — Download .txt use karo.", true);
  }
});

["dragenter", "dragover"].forEach(type =>
  drop.addEventListener(type, e => {
    e.preventDefault();
    drop.classList.add("over");
  })
);

["dragleave", "drop"].forEach(type =>
  drop.addEventListener(type, e => {
    e.preventDefault();
    drop.classList.remove("over");
  })
);

drop.addEventListener("drop", e => {
  if (e.dataTransfer.files.length) {
    input.files = e.dataTransfer.files;
    showFile();
  }
});

form.addEventListener("submit", async e => {
  e.preventDefault();
  const data = new FormData(form);
  const isColor = data.get("mode") === "color";

  btn.disabled = true;
  btn.classList.add("loading");
  progress.hidden = false;
  result.hidden = true;
  setStatus("");

  let seconds = 0;
  btnLabel.textContent = currentKind === "image" ? "Rendering... 0s" : "Converting... 0s";
  timerId = setInterval(() => {
    seconds += 1;
    btnLabel.textContent = currentKind === "image" ? `Rendering... ${seconds}s` : `Converting... ${seconds}s`;
  }, 1000);

  try {
    const response = await fetch("/convert", { method: "POST", body: data });
    const raw = await response.text();
    let json = null;
    try {
      json = raw ? JSON.parse(raw) : null;
    } catch {
      json = null;
    }
    if (!response.ok) {
      throw new Error(
        (json && json.error) ||
        ([502, 503, 504].includes(response.status)
          ? "Server timeout ya memory limit hit ho gayi. Chhota video (5–10s) ya chhota file size try karo."
          : `Server error (${response.status}). Dobara try karo.`)
      );
    }
    if (!json || !json.url) {
      throw new Error("Server se empty response aaya. Chhota video try karo.");
    }

    resultBadge.textContent = isColor ? "COLOR" : "B&W";
    resultBadge.classList.toggle("is-color", isColor);
    downloadLink.href = json.url;

    if (json.kind === "image") {
      player.pause();
      player.removeAttribute("src");
      player.hidden = true;
      resultImg.src = json.url;
      resultImg.hidden = false;
      resultHeading.textContent = "ASCII portrait ready";
      downloadLink.download = isColor ? "ascii_portrait_color.png" : "ascii_portrait_bw.png";
      downloadLabel.textContent = "Download PNG";
      currentTextUrl = json.text_url;
      copyTxtBtn.hidden = false;
      downloadTxtLink.href = json.text_url;
      downloadTxtLink.download = isColor ? "ascii_portrait_color.txt" : "ascii_portrait_bw.txt";
      downloadTxtLink.hidden = false;
    } else {
      resultImg.removeAttribute("src");
      resultImg.hidden = true;
      player.src = json.url;
      player.hidden = false;
      resultHeading.textContent = "ASCII video ready";
      downloadLink.download = isColor ? "ascii_color_video.mp4" : "ascii_bw_video.mp4";
      downloadLabel.textContent = "Download video";
      currentTextUrl = null;
      copyTxtBtn.hidden = true;
      downloadTxtLink.hidden = true;
    }

    result.hidden = false;
    setStatus("");
    result.scrollIntoView({ behavior: "smooth", block: "nearest" });
  } catch (err) {
    setStatus(err.message || "Kuch gadbad ho gayi. Dobara try karo.", true);
  } finally {
    clearInterval(timerId);
    timerId = null;
    btn.classList.remove("loading");
    btnLabel.textContent = currentKind === "image" ? "Create ASCII Portrait" : "Convert to ASCII";
    progress.hidden = true;
    btn.disabled = !input.files[0];
  }
});
