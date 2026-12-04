// Joylite Health Group's verified WhatsApp contact number (Cameroon).
const JOYLITE_WHATSAPP = "237683090689";
const JOYLITE_API_BASE = "https://joylite-api-v2sn.onrender.com";
const makeWhatsApp = (message) => "https://wa.me/" + JOYLITE_WHATSAPP + "?text=" + encodeURIComponent(message);

function wireWhatsAppLinks(root = document) {
  const mainChat = root.querySelector(".whatsapp-main");
  if (mainChat) mainChat.href = makeWhatsApp("Hello Joylite Health Group, I would like to make an enquiry.");
  root.querySelectorAll("[data-message]").forEach((link) => {
    link.href = makeWhatsApp(link.dataset.message);
    link.target = "_blank";
    link.rel = "noopener";
  });
}

async function loadSiteAssets() {
  try {
    const response = await fetch(JOYLITE_API_BASE + "/api/site-assets/", { headers: { Accept: "application/json" } });
    if (!response.ok) return;
    const payload = await response.json();
    const assets = payload.assets || {};
    if (assets.hero) {
      const hero = document.querySelector(".hero-img");
      if (hero) hero.src = assets.hero;
    }
    if (assets.logo) {
      document.querySelectorAll("[data-site-logo]").forEach((logo) => {
        logo.src = assets.logo;
        logo.hidden = false;
      });
      document.querySelectorAll(".brand-mark").forEach((mark) => { mark.hidden = true; });
    }
  } catch (error) {
    // Keep the built-in site branding and photos if the API is unavailable.
  }
}

async function loadManagedProducts() {
  const grid = document.querySelector("[data-product-catalogue]");
  if (!grid) return;
  try {
    const response = await fetch(JOYLITE_API_BASE + "/api/products/", { headers: { Accept: "application/json" } });
    if (!response.ok) return;
    const payload = await response.json();
    if (!Array.isArray(payload.products) || payload.products.length === 0) return;
    const fragment = document.createDocumentFragment();
    payload.products.forEach((product) => {
      const card = document.createElement("article");
      card.className = "product-card";
      const media = document.createElement("div");
      media.className = "product-image";
      const tag = document.createElement("span");
      tag.className = "product-tag";
      tag.textContent = product.category || "MEDICAL";
      media.append(tag);
      if (product.image) {
        const img = document.createElement("img");
        img.src = product.image;
        img.alt = product.name || "Joylite medical product";
        img.loading = "lazy";
        media.append(img);
      }
      const info = document.createElement("div");
      info.className = "product-info";
      const details = document.createElement("div");
      const name = document.createElement("h3");
      name.textContent = product.name || "Medical product";
      const description = document.createElement("p");
      description.textContent = product.description || "";
      details.append(name, description);
      const price = document.createElement("strong");
      price.textContent = product.price_label || "Ask for price";
      const order = document.createElement("a");
      order.className = "product-order";
      order.href = "#contact";
      order.dataset.message = product.whatsapp_message || ("Hello Joylite, I am interested in " + name.textContent + ".");
      order.textContent = product.in_stock ? "Enquire on WhatsApp ↗" : "Currently unavailable";
      if (!product.in_stock) order.setAttribute("aria-disabled", "true");
      info.append(details, price, order);
      card.append(media, info);
      fragment.append(card);
    });
    grid.replaceChildren(fragment);
    wireWhatsAppLinks(grid);
  } catch (error) {
    // Keep the static demo catalogue visible if the separate backend is unavailable.
  }
}

wireWhatsAppLinks();
loadSiteAssets();
loadManagedProducts();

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
