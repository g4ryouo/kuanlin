/* 寬林有限公司 KUANLIN — Navigation, Project Filter, Form Validation & GA4 Events */
(function () {
  "use strict";

  // Helper: Safe GA4 event dispatch (never sends PII, uses beacon for reliable outbound/tel/mailto tracking)
  function trackEvent(eventName, params) {
    if (typeof window.gtag === "function") {
      var payload = Object.assign({ transport_type: "beacon" }, params || {});
      window.gtag("event", eventName, payload);
    }
  }

  // Mobile navigation drawer
  var toggle = document.querySelector("[data-nav-toggle]");
  var mobileNav = document.querySelector("[data-nav-mobile]");
  if (toggle && mobileNav) {
    toggle.addEventListener("click", function () {
      var expanded = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!expanded));
      mobileNav.classList.toggle("is-open", !expanded);
    });
  }

  // CTA click tracking
  document.querySelectorAll("[data-cta]").forEach(function (el) {
    el.addEventListener("click", function () {
      trackEvent("cta_click", {
        cta_name: el.getAttribute("data-cta"),
        page_path: window.location.pathname
      });
    });
  });

  // Contact link click tracking (tel / mailto / line)
  document.querySelectorAll("[data-contact-method]").forEach(function (el) {
    el.addEventListener("click", function () {
      trackEvent("contact_click", {
        contact_method: el.getAttribute("data-contact-method"),
        page_path: window.location.pathname
      });
    });
  });

  // Project category filter
  var filterBtns = document.querySelectorAll("[data-filter]");
  var projectItems = document.querySelectorAll("[data-category]");
  if (filterBtns.length && projectItems.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var target = btn.getAttribute("data-filter");
        trackEvent("project_filter", { filter_category: target, page_path: window.location.pathname });
        filterBtns.forEach(function (b) {
          b.setAttribute("aria-pressed", String(b === btn));
        });
        projectItems.forEach(function (item) {
          var cats = (item.getAttribute("data-category") || "").split(",");
          var show = target === "all" || cats.indexOf(target) !== -1;
          item.hidden = !show;
        });
      });
    });
  }

  // Restrained single-pass scroll reveal & subtle hero parallax (respects prefers-reduced-motion)
  var reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var revealEls = document.querySelectorAll("[data-reveal]");
  if (revealEls.length) {
    if (reducedMotion || !("IntersectionObserver" in window)) {
      revealEls.forEach(function (el) { el.classList.add("is-revealed"); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-revealed");
            io.unobserve(entry.target);
          }
        });
      }, { threshold: 0.12, rootMargin: "0px 0px -32px 0px" });
      revealEls.forEach(function (el) { io.observe(el); });
    }
  }

  var heroPhoto = document.querySelector("[data-parallax]");
  if (heroPhoto && !reducedMotion && window.innerWidth >= 1024) {
    var ticking = false;
    window.addEventListener("scroll", function () {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () {
        var y = Math.min(window.scrollY, 500);
        heroPhoto.style.transform = "scale(1.04) translateY(" + (y * 0.04).toFixed(1) + "px)";
        ticking = false;
      });
    }, { passive: true });
  }

  // Top scroll progress hairline + scrolled header elevation + desktop back-to-top
  var header = document.querySelector(".site-header");
  var backTop = document.createElement("button");
  backTop.type = "button";
  backTop.className = "back-to-top";
  backTop.textContent = "回到頂部";
  backTop.setAttribute("aria-label", "回到頁面頂部");
  backTop.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: reducedMotion ? "auto" : "smooth" });
  });
  document.body.appendChild(backTop);

  if (header) {
    var prog = document.createElement("div");
    prog.className = "scroll-progress";
    prog.setAttribute("aria-hidden", "true");
    header.appendChild(prog);
    window.addEventListener("scroll", function () {
      var y = window.scrollY;
      var docH = document.documentElement.scrollHeight - window.innerHeight;
      var pct = docH > 0 ? Math.min(1, Math.max(0, y / docH)) : 0;
      prog.style.transform = "scaleX(" + pct.toFixed(4) + ")";
      header.classList.toggle("is-scrolled", y > 12);
      backTop.classList.toggle("is-visible", y > 560);
    }, { passive: true });
  }

  // Smooth KPI number count-up (tabular-nums, zero layout shift)
  var kpiEls = document.querySelectorAll("[data-count-to]");
  if (kpiEls.length && !reducedMotion) {
    var runCount = function (el) {
      var target = parseInt(el.getAttribute("data-count-to"), 10);
      var suffix = el.getAttribute("data-count-suffix") || "";
      var start = performance.now();
      var dur = 750;
      var step = function (now) {
        var t = Math.min(1, (now - start) / dur);
        var eased = 1 - Math.pow(1 - t, 3);
        var val = Math.round(target * eased);
        el.textContent = val.toLocaleString("en-US") + suffix;
        if (t < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    kpiEls.forEach(runCount);
  }

  // Editorial Lightbox for clickable engineering gallery images
  var zoomables = document.querySelectorAll("[data-zoom-src]");
  if (zoomables.length && typeof HTMLDialogElement !== "undefined") {
    var dlg = document.createElement("dialog");
    dlg.className = "lightbox-dialog";
    dlg.innerHTML =
      '<div class="lightbox-inner">' +
      '<img src="" alt="">' +
      '<div class="lightbox-caption"><span class="lb-text"></span><button type="button" class="lightbox-close">關閉</button></div>' +
      '</div>';
    document.body.appendChild(dlg);
    var lbImg = dlg.querySelector("img");
    var lbText = dlg.querySelector(".lb-text");
    dlg.querySelector(".lightbox-close").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });

    zoomables.forEach(function (fig) {
      fig.addEventListener("click", function () {
        lbImg.src = fig.getAttribute("data-zoom-src");
        lbImg.alt = fig.getAttribute("data-zoom-caption") || "";
        lbText.textContent = fig.getAttribute("data-zoom-caption") || "";
        dlg.showModal();
      });
    });
  }

  // Mobile pill tabs <-> horizontal snap carousel sync
  document.querySelectorAll("[data-carousel-wrap]").forEach(function (wrap) {
    var track = wrap.querySelector(".mobile-carousel");
    var tabs = wrap.querySelectorAll(".mobile-pill-tab");
    var counter = wrap.querySelector("[data-carousel-counter]");
    if (!track) return;
    var cards = Array.prototype.slice.call(track.children);
    var total = cards.length;

    var setActive = function (idx) {
      tabs.forEach(function (t, i) {
        t.setAttribute("aria-selected", String(i === idx));
      });
      if (counter) counter.textContent = (idx + 1) + " / " + total;
    };

    tabs.forEach(function (tab, idx) {
      tab.addEventListener("click", function () {
        var card = cards[idx];
        if (!card) return;
        track.scrollTo({ left: card.offsetLeft - track.offsetLeft, behavior: reducedMotion ? "auto" : "smooth" });
        setActive(idx);
      });
    });

    var scrollTimer = null;
    track.addEventListener("scroll", function () {
      if (scrollTimer) clearTimeout(scrollTimer);
      scrollTimer = setTimeout(function () {
        var left = track.scrollLeft;
        var bestIdx = 0;
        var bestDist = Infinity;
        cards.forEach(function (card, idx) {
          var dist = Math.abs((card.offsetLeft - track.offsetLeft) - left);
          if (dist < bestDist) {
            bestDist = dist;
            bestIdx = idx;
          }
        });
        setActive(bestIdx);
      }, 60);
    }, { passive: true });
  });

  // FAQ accordion expand tracking + Guide 75% read depth tracking
  document.querySelectorAll("details.faq-item").forEach(function (det) {
    det.addEventListener("toggle", function () {
      if (det.open) {
        var summary = det.querySelector("summary");
        trackEvent("faq_toggle", {
          question: summary ? summary.textContent.trim().slice(0, 80) : "",
          page_path: window.location.pathname
        });
      }
    });
  });

  if (window.location.pathname.indexOf("/guides/") === 0 && window.location.pathname !== "/guides/") {
    var guideReadSent = false;
    window.addEventListener("scroll", function () {
      if (guideReadSent) return;
      var docH = document.documentElement.scrollHeight - window.innerHeight;
      if (docH > 0 && (window.scrollY / docH) >= 0.75) {
        guideReadSent = true;
        trackEvent("guide_read", { page_path: window.location.pathname });
      }
    }, { passive: true });
  }

  // Contact form handling (structured lead capture)
  var form = document.querySelector("[data-contact-form]");
  if (form) {
    var started = false;
    form.addEventListener("input", function () {
      if (!started) {
        started = true;
        trackEvent("form_start", { form_id: "project_inquiry" });
      }
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var status = form.querySelector("[data-form-status]");
      var submitBtn = form.querySelector('button[type="submit"]');

      // Basic client-side validation
      var company = form.querySelector('[name="company"]').value.trim();
      var contact = form.querySelector('[name="contact"]').value.trim();
      var email = form.querySelector('[name="email"]').value.trim();
      var spaceType = form.querySelector('[name="space_type"]').value;
      var message = form.querySelector('[name="message"]').value.trim();
      var consent = form.querySelector('[name="consent"]').checked;

      if (!company || !contact || !email || !spaceType || !message || !consent) {
        status.textContent = "請完整填寫必填欄位並勾選個資告知確認。";
        status.className = "form-status is-visible is-error";
        return;
      }

      // POST to Cloudflare Pages Function (/api/contact)
      var endpoint = form.getAttribute("action");
      if (endpoint) {
        submitBtn.disabled = true;
        status.textContent = "正在送出需求，請稍候...";
        status.className = "form-status is-visible";

        fetch(endpoint, {
          method: "POST",
          body: new FormData(form),
          headers: { Accept: "application/json" }
        })
          .then(function (res) {
            return res.json().then(function (data) {
              return { ok: res.ok, data: data };
            });
          })
          .then(function (result) {
            if (result.ok && result.data && result.data.ok) {
              status.textContent = "已收到您的專案需求並同步通知寬林窗口，將於 1–2 個工作日內與您聯繫。";
              status.className = "form-status is-visible is-success";
              form.reset();
              trackEvent("generate_lead", { form_id: "project_inquiry" });
              return;
            }
            if (result.data && result.data.error === "LINE_NOT_CONFIGURED") {
              var subject = encodeURIComponent("[官網專案諮詢] " + company + " - " + spaceType);
              var body = encodeURIComponent(
                "公司名稱：" + company + "\n" +
                "聯絡人：" + contact + "\n" +
                "Email：" + email + "\n" +
                "場域類型：" + spaceType + "\n" +
                "需求說明：\n" + message
              );
              status.textContent = "正在為您開啟郵件軟體寄送至 jack@kuanlin.tw，或可直接撥打 02-2885-6669。";
              status.className = "form-status is-visible is-success";
              trackEvent("generate_lead", { form_id: "project_inquiry", method: "mailto_fallback" });
              trackEvent("contact_click", { contact_method: "email_fallback", page_path: window.location.pathname });
              window.location.href = "mailto:jack@kuanlin.tw?subject=" + subject + "&body=" + body;
              return;
            }
            throw new Error("submit failed");
          })
          .catch(function () {
            status.textContent = "表單暫時無法送出，請直接來電 02-2885-6669 或開啟陳冠璋數位名片聯繫。";
            status.className = "form-status is-visible is-error";
          })
          .finally(function () {
            submitBtn.disabled = false;
          });
      }
    });
  }
})();
