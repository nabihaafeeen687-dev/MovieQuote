const promptInput = document.querySelector("#prompt");
const countLabel = document.querySelector("#character-count");

function updateCount() {
  if (promptInput && countLabel) {
    countLabel.textContent = `${promptInput.value.length} / 500`;
  }
}

promptInput?.addEventListener("input", updateCount);
updateCount();

document.querySelectorAll(".sample-chip").forEach((button) => {
  button.addEventListener("click", () => {
    if (!promptInput) return;
    promptInput.value = button.dataset.prompt || "";
    updateCount();
    promptInput.focus();
  });
});

document.querySelector(".copy-button")?.addEventListener("click", async (event) => {
  const toast = document.querySelector(".toast");
  try {
    await navigator.clipboard.writeText(event.currentTarget.dataset.copy || "");
    toast.textContent = "Dialogue copied.";
    toast.classList.add("visible");
    window.setTimeout(() => toast.classList.remove("visible"), 1800);
  } catch (error) {
    console.error("Could not copy dialogue:", error);
    toast.textContent = "Clipboard access is unavailable.";
    toast.classList.add("visible");
    window.setTimeout(() => toast.classList.remove("visible"), 2500);
  }
});
