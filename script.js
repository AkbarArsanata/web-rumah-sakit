// === Navigasi antar section ===
function showPage(pageId, el) {
  document.querySelectorAll("section").forEach(sec => sec.classList.remove("active"));
  const target = document.getElementById(pageId);
  if (target) target.classList.add("active");

  document.querySelectorAll("nav ul li a").forEach(a => a.classList.remove("active"));
  if (el) el.classList.add("active");

  window.scrollTo({ top: 0, behavior: "smooth" });

  // Tutup menu jika di HP
  const navMenu = document.getElementById("navMenu");
  if (navMenu.classList.contains("show")) navMenu.classList.remove("show");
}

// === Toggle menu di HP ===
const menuToggle = document.getElementById("menuToggle");
const navMenu = document.getElementById("navMenu");

menuToggle.addEventListener("click", () => {
  navMenu.classList.toggle("show");
});

// === Modal Gambar ===
function openImage(img) {
  const modal = document.getElementById("imgModal");
  const modalImg = document.getElementById("modalImg");
  const caption = document.getElementById("caption");

  modal.style.display = "flex";
  modalImg.src = img.src;
  caption.textContent = img.alt;
}

function closeImage() {
  document.getElementById("imgModal").style.display = "none";
}
