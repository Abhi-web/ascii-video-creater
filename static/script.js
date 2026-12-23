const form = document.getElementById("form");
const input = document.getElementById("video");
const drop = document.getElementById("drop");
const dropEmpty = document.getElementById("drop-empty");
const fileReady = document.getElementById("file-ready");
const srcPreview = document.getElementById("src-preview");
const fileNameEl = document.getElementById("file-name");
const fileInfoEl = document.getElementById("file-info");
const clearFileBtn = document.getElementById("clear-file");
const btn = document.getElementById("btn");
const btnLabel = btn.querySelector(".btn-label");
const progress = document.getElementById("progress");
const statusText = document.getElementById("status");
const result = document.getElementById("result");
const resultBadge = document.getElementById("result-badge");
const player = document.getElementById("player");
const downloadLink = document.getElementById("download");
const resetBtn = document.getElementById("reset-btn");

let previewUrl = null;
let timerId = null;

function formatSize(bytes) {
  return bytes < 1024 * 1024
    ? `${(bytes / 1024).toFixed(0)} KB`
    : `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function setStatus(message, isError = false) {
  statusText.hidden = !message;
  statusText.className = isError ? "status error" : "status";
  statusText.textContent = message;
}

function clearPreviewUrl() {
  if (previewUrl) {
    URL.revokeObjectURL(previewUrl);
    previewUrl = null;
  }
  srcPreview.removeAttribute("src");
  srcPreview.load();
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

  drop.classList.add("has-file");
  dropEmpty.hidden = true;
  fileReady.hidden = false;
  fileNameEl.textContent = file.name;
  fileInfoEl.textContent = formatSize(file.size);
  btn.disabled = false;
  setStatus("");

  previewUrl = URL.createObjectURL(file);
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

function resetAll() {
  input.value = "";
  result.hidden = true;
  player.pause();
  player.removeAttribute("src");
  player.load();
  setStatus("");
  showFile();
}

input.addEventListener("change", showFile);

clearFileBtn.addEventListener("click", e => {
  e.preventDefault();
  e.stopPropagation();
  input.value = "";
  showFile();
});

resetBtn.addEventListener("click", resetAll);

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
  btnLabel.textContent = "Converting... 0s";
  timerId = setInterval(() => {
    seconds += 1;
    btnLabel.textContent = `Converting... ${seconds}s`;
  }, 1000);

  try {
    const response = await fetch("/convert", { method: "POST", body: data });
    const json = await response.json();
    if (!response.ok) throw new Error(json.error);

    player.src = json.url;
    downloadLink.href = json.url;
    downloadLink.download = isColor ? "ascii_color_video.mp4" : "ascii_bw_video.mp4";
    resultBadge.textContent = isColor ? "COLOR" : "B&W";
    resultBadge.classList.toggle("is-color", isColor);
    result.hidden = false;
    setStatus("");
    result.scrollIntoView({ behavior: "smooth", block: "nearest" });
  } catch (err) {
    setStatus(err.message || "Kuch gadbad ho gayi. Dobara try karo.", true);
  } finally {
    clearInterval(timerId);
    timerId = null;
    btn.classList.remove("loading");
    btnLabel.textContent = "Convert to ASCII";
    progress.hidden = true;
    btn.disabled = !input.files[0];
  }
});
