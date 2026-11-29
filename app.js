// Replace this demo number with Joylite's verified WhatsApp Business number before public promotion.
const JOYLITE_WHATSAPP = "237000000000";
const makeWhatsApp = (message) => "https://wa.me/" + JOYLITE_WHATSAPP + "?text=" + encodeURIComponent(message);
const mainChat = document.querySelector(".whatsapp-main");
if (mainChat) mainChat.href = makeWhatsApp("Hello Joylite Health Group, I would like to make an enquiry.");
document.querySelectorAll("[data-message]").forEach((link) => {
  link.href = makeWhatsApp(link.dataset.message);
  link.target = "_blank";
  link.rel = "noopener";
});
const toggle = document.querySelector(".menu-toggle");
const nav = document.querySelector(".nav");
toggle?.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  toggle.setAttribute("aria-expanded", String(open));
  toggle.textContent = open ? "×" : "☰";
});
nav?.querySelectorAll("a").forEach((link) => link.addEventListener("click", () => {
  nav.classList.remove("open");
  toggle?.setAttribute("aria-expanded", "false");
  if (toggle) toggle.textContent = "☰";
}));
document.querySelector("#year").textContent = new Date().getFullYear();