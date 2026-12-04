/* Oakmere site script.
   Settings, prices and Amazon links live in /data/products.js — edit them there, not here. */
(function () {
  "use strict";
  var DATA = window.OAKMERE || { settings: {}, products: [] };
  var S = DATA.settings || {};
  var doc = document.documentElement;
  var store = function (k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* Open each new page at the top (keeps back/forward and #links working) */
  try {
    var navType = (performance.getEntriesByType && performance.getEntriesByType("navigation")[0] || {}).type;
    if (!location.hash && navType !== "back_forward") {
      if ("scrollRestoration" in history) history.scrollRestoration = "manual";
      window.scrollTo(0, 0);
    }
  } catch (e) {}

  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- Products: prices, buy buttons and coming-soon states from /data/products.js ---------- */
  var byId = {};
  (DATA.products || []).forEach(function (p) { byId[p.id] = p; });
  function amazonCA(p) {
    if (p.asinCA) return "https://www.amazon.ca/dp/" + p.asinCA;
    if (p.linkCA) return p.linkCA;
    return "https://www.amazon.ca/s?k=" + encodeURIComponent("Oakmere " + p.name);
  }
  function amazonUS(p) { return p.asinUS ? "https://www.amazon.com/dp/" + p.asinUS : ""; }
  function isAvailable(p) { return p.status === "available"; }
  function buyButton(p, big) {
    var a = document.createElement("a");
    a.className = "btn btn-buy" + (big ? " btn-lg" : "");
    a.href = amazonCA(p); a.target = "_blank"; a.rel = "noopener sponsored";
    a.textContent = big ? "Buy on Amazon.ca" : "Buy on Amazon";
    return a;
  }
  function notifyButton(p, big) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "btn btn-notify" + (big ? " btn-lg" : "");
    b.setAttribute("data-notify", p.name); b.textContent = "Notify me";
    return b;
  }
  $$("[data-pid]").forEach(function (box) {
    var p = byId[box.getAttribute("data-pid")];
    if (!p) return;
    var big = box.classList.contains("pdp");
    $$('[data-f="price"]', box).forEach(function (el) {
      el.textContent = isAvailable(p) ? (p.priceCAD ? "C$" + p.priceCAD : "") : "Coming soon";
    });
    $$('[data-f="action"]', box).forEach(function (slot) {
      var hasBuy = slot.querySelector(".btn-buy[href]");
      if (isAvailable(p)) {
        if (hasBuy) { hasBuy.href = amazonCA(p); }
        else { slot.innerHTML = ""; slot.appendChild(buyButton(p, big)); }
      } else if (hasBuy) {
        slot.innerHTML = ""; slot.appendChild(notifyButton(p, big));
      }
    });
    $$('[data-f="us"]', box).forEach(function (el) {
      var us = isAvailable(p) ? amazonUS(p) : "";
      if (us) {
        el.innerHTML = 'In the United States? <a target="_blank" rel="noopener sponsored">Buy on Amazon.com</a>';
        el.querySelector("a").href = us; el.hidden = false;
      } else { el.hidden = true; }
    });
  });
  /* Keep the Product structured data in step with the data file */
  (function () {
    var ld = document.getElementById("ld");
    if (!ld) return;
    try {
      var data = JSON.parse(ld.textContent), changed = false;
      (data["@graph"] || []).forEach(function (n) {
        if (n["@type"] !== "Product" || !byId[n.sku]) return;
        var p = byId[n.sku];
        if (!isAvailable(p) || !p.priceCAD) { if (n.offers) { delete n.offers; changed = true; } return; }
        var offers = [{ "@type": "Offer", url: amazonCA(p), price: p.priceCAD, priceCurrency: "CAD", availability: "https://schema.org/InStock",
          itemCondition: "https://schema.org/NewCondition", eligibleRegion: { "@type": "Country", name: "CA" }, seller: { "@type": "Organization", name: "Amazon.ca" } }];
        if (p.asinUS && p.priceUSD) offers.push({ "@type": "Offer", url: amazonUS(p), price: p.priceUSD, priceCurrency: "USD", availability: "https://schema.org/InStock",
          itemCondition: "https://schema.org/NewCondition", eligibleRegion: { "@type": "Country", name: "US" }, seller: { "@type": "Organization", name: "Amazon.com" } });
        if (JSON.stringify(n.offers) !== JSON.stringify(offers)) { n.offers = offers; changed = true; }
      });
      if (changed) ld.textContent = JSON.stringify(data);
    } catch (e) {}
  })();
  if (S.shopUrl) $$("[data-shop]").forEach(function (a) { a.href = S.shopUrl; });
  if (S.pinterestUrl) $$("[data-pin-follow]").forEach(function (a) { a.href = S.pinterestUrl; });

  /* ---------- Navigation drawer (phones and tablets) ---------- */
  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("nav");
  var scrim = document.querySelector(".nav-scrim");
  var closeBtn = document.querySelector(".nav-close");
  function setMenu(open) {
    if (!nav) return;
    nav.classList.toggle("open", open);
    document.body.classList.toggle("nav-open", open);
    if (scrim) scrim.hidden = !open;
    if (menuBtn) menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) { var first = nav.querySelector(".nav-main a"); if (first) first.focus(); }
    else if (menuBtn && document.activeElement && nav.contains(document.activeElement)) menuBtn.focus();
  }
  if (menuBtn) menuBtn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setMenu(false); });
  if (scrim) scrim.addEventListener("click", function () { setMenu(false); });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && nav && nav.classList.contains("open")) setMenu(false); });
  window.addEventListener("resize", function () { if (window.innerWidth > 1060 && nav && nav.classList.contains("open")) setMenu(false); });

  /* ---------- Footer groups: collapsed on phones ---------- */
  var mqFoot = window.matchMedia("(max-width:640px)");
  function setFooter() { $$(".fcol").forEach(function (d) { d.open = !mqFoot.matches; }); }
  setFooter();
  if (mqFoot.addEventListener) mqFoot.addEventListener("change", setFooter);

  /* ---------- Product gallery ---------- */
  $$("[data-gallery]").forEach(function (g) {
    var main = g.querySelector(".gallery-main img");
    $$(".thumbs button", g).forEach(function (b) {
      b.addEventListener("click", function () {
        main.src = b.getAttribute("data-src"); main.alt = b.getAttribute("data-alt");
        $$(".thumbs button", g).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      });
    });
  });

  /* ---------- "From the gallery" strip: latest Pinterest pins, drifting left to right ----------
     /api/pins (functions/api/pins.js) reads the public Pinterest feed. If it returns nothing,
     the strip keeps the Oakmere pins built into the page. */
  var marquees = $$("[data-pin-marquee]");
  function fillTrack(track) {
    var cards = Array.prototype.slice.call(track.children);
    if (!cards.length) return;
    var guard = 0;
    while (track.scrollWidth < window.innerWidth * 2 && guard++ < 6) cards.forEach(function (c) { track.appendChild(c.cloneNode(true)); });
    Array.prototype.slice.call(track.children).forEach(function (c) {
      var d = c.cloneNode(true); d.setAttribute("aria-hidden", "true"); d.tabIndex = -1; track.appendChild(d);
    });
    track.style.setProperty("--pin-dur", Math.max(40, Math.round(track.scrollWidth / 2 / 28)) + "s");
  }
  function showPins(pins) {
    marquees.forEach(function (m) {
      var track = m.querySelector(".pin-track");
      track.innerHTML = "";
      pins.forEach(function (p) {
        var a = document.createElement("a");
        a.className = "pin-card"; a.href = p.link; a.target = "_blank"; a.rel = "noopener";
        var img = document.createElement("img");
        img.src = p.image; img.alt = p.title; img.loading = "lazy"; img.decoding = "async"; img.width = 236; img.height = 354;
        a.appendChild(img); track.appendChild(a);
      });
      fillTrack(track);
    });
  }
  if (marquees.length) {
    marquees.forEach(function (m) {
      fillTrack(m.querySelector(".pin-track"));
      m.addEventListener("touchstart", function () { m.classList.add("paused"); }, { passive: true });
      m.addEventListener("touchend", function () { setTimeout(function () { m.classList.remove("paused"); }, 2500); });
    });
    if (window.fetch && /^https?:$/.test(location.protocol)) {
      fetch("/api/pins", { headers: { Accept: "application/json" } })
        .then(function (r) { return r.ok && /json/.test(r.headers.get("content-type") || "") ? r.json() : null; })
        .then(function (d) {
          var ok = d && Array.isArray(d.pins) ? d.pins.filter(function (p) {
            return p && /^https:\/\/([a-z]+\.)?pinterest\.[a-z.]+\/pin\//i.test(p.link) && /^https:\/\/i\.pinimg\.com\//i.test(p.image);
          }) : [];
          if (ok.length >= 4) showPins(ok);
        })
        .catch(function () {});
    }
  }

  /* ---------- Email sign-up, 10% pop-up and "Notify me" ---------- */
  var DONE_KEY = "oakmere_signup_done";
  function validEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); }
  $$("form[data-signup]").forEach(function (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var input = form.querySelector("input[type=email]");
      var msg = form.querySelector(".form-msg");
      var email = (input.value || "").trim();
      var product = form.getAttribute("data-notify-product") || "";
      if (!validEmail(email)) { msg.textContent = "Please enter a valid email address."; input.focus(); return; }
      var finish = function (text) {
        msg.textContent = text; store(DONE_KEY, "1"); input.value = "";
        var dlg = form.closest("dialog"); if (dlg) setTimeout(function () { dlg.close(); }, 2400);
      };
      var endpoint = (product && S.notifyFormUrl) ? S.notifyFormUrl : S.mailerliteFormUrl;
      if (endpoint && endpoint.indexOf("http") === 0) {
        var fd = new FormData();
        fd.append("fields[email]", email); fd.append("ml-submit", "1"); fd.append("anticsrf", "true");
        fetch(endpoint, { method: "POST", body: fd, mode: "no-cors" })
          .then(function () { finish(product ? "Thanks! We will email you when it launches." : "Thanks! Check your inbox to confirm and get your 10% code."); })
          .catch(function () { msg.textContent = "Something went wrong. Please try again."; });
      } else if (S.contactEmail && S.contactEmail.indexOf("@") > 0) {
        var subject = product ? "Notify me: Oakmere " + product : "Oakmere email sign-up: 10% off + care tips";
        var body = (product ? "Please email me when the Oakmere " + product + " is available." : "Please add me to the Oakmere email list.") +
          "\n\nEmail: " + email + "\n\nI agree to receive emails from Oakmere (Denejo Inc.) with offers, launch news and care tips. I can unsubscribe anytime.";
        window.location.href = "mailto:" + S.contactEmail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
        finish("Your email app opened with your request. Press send to finish.");
      } else {
        msg.textContent = "Sign-up is not available yet. Please check back soon.";
      }
    });
  });
  function wireDialog(d) {
    if (!d || typeof d.showModal !== "function") return false;
    $$("[data-close]", d).forEach(function (b) { b.addEventListener("click", function () { d.close(); }); });
    d.addEventListener("click", function (ev) { if (ev.target === d) d.close(); });
    return true;
  }
  var notifyDlg = document.getElementById("notify-popup");
  if (wireDialog(notifyDlg)) {
    document.addEventListener("click", function (ev) {
      var b = ev.target.closest && ev.target.closest("[data-notify]");
      if (!b) return;
      var name = b.getAttribute("data-notify");
      notifyDlg.querySelector("[data-notify-name]").textContent = "Oakmere " + name;
      notifyDlg.querySelector("form").setAttribute("data-notify-product", name);
      notifyDlg.querySelector(".form-msg").textContent = "";
      notifyDlg.showModal();
    });
  }
  var popup = document.getElementById("signup-popup");
  var skip = /^\/(privacy|contact)\/?$/.test(location.pathname) || store(DONE_KEY) === "1";
  if (wireDialog(popup)) {
    popup.addEventListener("close", function () { store(DONE_KEY, "1"); });
    if (!skip) {
      setTimeout(function () {
        if (store(DONE_KEY) === "1" || document.querySelector("dialog[open]") || (nav && nav.classList.contains("open"))) return;
        popup.showModal();
      }, (S.popupDelaySeconds || 6) * 1000);
    }
  }
})();

/* ---------- Shop all: filter chips ---------- */
(function () {
  var chips = document.querySelectorAll(".fchip"); if (!chips.length) return;
  var cards = document.querySelectorAll(".shop-grid .pcard"), count = document.querySelector("[data-count]");
  function apply(f) {
    var n = 0;
    cards.forEach(function (c) { var show = f === "all" || (" " + c.getAttribute("data-tags") + " ").indexOf(" " + f + " ") > -1; c.hidden = !show; if (show) n++; });
    chips.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-filter") === f ? "true" : "false"); });
    if (count) count.textContent = n;
  }
  chips.forEach(function (b) { b.addEventListener("click", function () { apply(b.getAttribute("data-filter")); try { history.replaceState(null, "", b.getAttribute("data-filter") === "all" ? location.pathname : "#" + b.getAttribute("data-filter")); } catch (e) {} }); });
  var h = location.hash.slice(1); if (h && document.querySelector('.fchip[data-filter="' + h + '"]')) apply(h);
})();
