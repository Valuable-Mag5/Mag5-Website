// MAG5 website: menu, appear-on-scroll, home page slideshow, target slideshow, gallery filter and picture viewer,
// enquiry form.
(function () {
  "use strict";

  // ---- menu on a phone
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }
  document.querySelectorAll(".sub-toggle").forEach(function (b) {
    b.addEventListener("click", function () {
      var sub = b.parentElement.querySelector(".sub");
      var open = sub.classList.toggle("open");
      b.setAttribute("aria-expanded", String(open));
    });
  });

  // ---- appear on scroll
  var rise = document.querySelectorAll(".rise");
  if ("IntersectionObserver" in window && rise.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    rise.forEach(function (el) { io.observe(el); });
  } else {
    rise.forEach(function (el) { el.classList.add("in"); });
  }

  // ---- home page: the pictures at the top change every few seconds
  var slides = document.querySelectorAll(".hero-slides .hero-bg");
  var heroIn = document.querySelector(".hero .hero-in");
  if (slides.length > 1 && heroIn) {
    var shown = 0;
    var wanted = 0;
    var paused = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var fetchPicture = function (im) {
      if (im.dataset.src) { im.src = im.dataset.src; im.removeAttribute("data-src"); }
    };
    var dots = document.createElement("div");
    dots.className = "hero-dots";
    dots.setAttribute("role", "group");
    dots.setAttribute("aria-label", "Pictures");
    var buttons = Array.prototype.map.call(slides, function (im, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", "Picture " + (i + 1) + " of " + slides.length);
      if (i === 0) { b.setAttribute("aria-current", "true"); }
      b.addEventListener("click", function () { go(i); restart(); });
      dots.appendChild(b);
      return b;
    });
    var pause = document.createElement("button");
    pause.type = "button";
    pause.className = "hero-pause";
    var label = function () {
      pause.textContent = paused ? "▶" : "II";
      pause.setAttribute("aria-label", paused ? "Let the pictures change" : "Stop the pictures changing");
    };
    pause.addEventListener("click", function () { paused = !paused; label(); restart(); });
    label();
    dots.appendChild(pause);
    heroIn.appendChild(dots);

    var go = function (i) {
      i = (i + slides.length) % slides.length;
      wanted = i;
      var im = slides[i];
      var change = function () {
        if (wanted !== i || shown === i) { return; }
        slides[shown].classList.remove("is-on");
        buttons[shown].removeAttribute("aria-current");
        im.classList.add("is-on");
        buttons[i].setAttribute("aria-current", "true");
        shown = i;
        fetchPicture(slides[(i + 1) % slides.length]);       // have the next one ready
      };
      fetchPicture(im);
      if (im.complete && im.naturalWidth) { change(); } else { im.addEventListener("load", change, { once: true }); }
    };
    var timer = null;
    var restart = function () {
      window.clearInterval(timer);
      if (!paused) {
        timer = window.setInterval(function () { if (!document.hidden) { go(shown + 1); } }, 3500);   // time each picture stays, in thousandths of a second
      }
    };
    window.addEventListener("load", function () { fetchPicture(slides[1]); });
    restart();
  }

  // ---- the kinds of target, one after another (home page and the top of the Moving targets page)
  document.querySelectorAll(".slideshow").forEach(function (show) {
    var items = show.querySelectorAll(".slide");
    if (items.length < 2) { return; }
    var now = 0;
    var stopped = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var clock = null;
    var bar = document.createElement("div");
    bar.className = "slide-bar";
    var marks = Array.prototype.map.call(items, function (item, i) {
      var name = item.querySelector("figcaption b");
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", "Show: " + (name ? name.textContent : "picture " + (i + 1)));
      if (i === 0) { b.setAttribute("aria-current", "true"); }
      b.addEventListener("click", function () { to(i); wind(); });
      bar.appendChild(b);
      return b;
    });
    var stop = document.createElement("button");
    stop.type = "button";
    stop.className = "slide-pause";
    var name = function () {
      stop.textContent = stopped ? "▶" : "II";
      stop.setAttribute("aria-label", stopped ? "Let the pictures change" : "Stop the pictures changing");
    };
    var to = function (i) {
      i = (i + items.length) % items.length;
      if (i === now) { return; }
      items[now].classList.remove("is-on");
      marks[now].removeAttribute("aria-current");
      items[i].classList.add("is-on");
      marks[i].setAttribute("aria-current", "true");
      now = i;
    };
    var wind = function () {
      window.clearInterval(clock);
      if (!stopped) {
        clock = window.setInterval(function () { if (!document.hidden) { to(now + 1); } }, 3500);   // time each picture stays, in thousandths of a second
      }
    };
    stop.addEventListener("click", function () { stopped = !stopped; name(); wind(); });
    name();
    bar.appendChild(stop);
    show.appendChild(bar);
    // the pictures behind the first are fetched at once, so that none appears half loaded
    Array.prototype.forEach.call(show.querySelectorAll("img[loading=lazy]"), function (im, i) { if (i > 0) { im.loading = "eager"; } });
    wind();
  });

  // ---- gallery filter
  var filters = document.querySelectorAll(".filters button");
  filters.forEach(function (b) {
    b.addEventListener("click", function () {
      var kind = b.dataset.kind;
      filters.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      document.querySelectorAll(".shots a").forEach(function (a) {
        a.hidden = !(kind === "all" || a.dataset.kind === kind);
      });
    });
  });

  // ---- picture viewer
  var box = document.getElementById("lightbox");
  if (box && typeof box.showModal === "function") {
    var img = box.querySelector("img");
    var cap = box.querySelector("figcaption");
    var list = [];
    var at = 0;
    var show = function (i) {
      at = (i + list.length) % list.length;
      var a = list[at];
      img.src = a.href;
      img.alt = a.querySelector("img").alt;
      cap.textContent = img.alt;
    };
    document.querySelectorAll(".shots").forEach(function (group) {
      group.addEventListener("click", function (e) {
        var a = e.target.closest("a");
        if (!a) { return; }
        e.preventDefault();
        list = Array.prototype.filter.call(group.querySelectorAll("a"), function (x) { return !x.hidden; });
        show(list.indexOf(a));
        box.showModal();
      });
    });
    box.querySelector(".prev").addEventListener("click", function () { show(at - 1); });
    box.querySelector(".next").addEventListener("click", function () { show(at + 1); });
    box.querySelector(".lightbox-close").addEventListener("click", function () { box.close(); });
    box.addEventListener("click", function (e) { if (e.target === box) { box.close(); } });
    box.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { show(at - 1); }
      if (e.key === "ArrowRight") { show(at + 1); }
    });
  }

  // ---- enquiry form: the site has no server program. With a Web3Forms access key in the form, the enquiry is
  //      posted to Web3Forms, which emails it on. Without a key, the form opens the visitor's own mail program.
  var form = document.getElementById("enquiry-form");
  if (form) {
    var note = document.getElementById("enquiry-note");
    var send = form.querySelector("button[type=submit]");
    var say = function (text, bad) {
      if (note) { note.textContent = text; note.classList.toggle("bad", Boolean(bad)); }
    };
    var byMail = function (f) {
      var lines = [
        "Name: " + (f.get("name") || ""),
        "Organisation: " + (f.get("organisation") || ""),
        "Phone: " + (f.get("phone") || ""),
        "Email: " + (f.get("email") || ""),
        "Interested in: " + (f.get("interest") || ""),
        "",
        String(f.get("message") || "")
      ];
      var subject = "Website enquiry: " + (f.get("interest") || "MAG5");
      window.location.href = "mailto:enquiry@mag5.in?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(lines.join("\n"));
      say("Your mail program should now open with the enquiry filled in. If it does not, write to enquiry@mag5.in.");
    };
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = new FormData(form);
      if (!f.get("access_key") || !window.fetch) { byMail(f); return; }
      var data = {};
      f.forEach(function (value, key) { data[key] = value; });
      data.subject = "Website enquiry: " + (f.get("interest") || "MAG5");
      if (send) { send.disabled = true; }
      say("Sending your enquiry…");
      window.fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(data)
      }).then(function (answer) {
        return answer.json();
      }).then(function (result) {
        if (!result.success) { throw new Error(result.message || "not accepted"); }
        form.reset();
        say("Thank you. Your enquiry has been sent, and we will write back to you.");
      }).catch(function () {
        say("The enquiry could not be sent. Please write to enquiry@mag5.in.", true);
      }).then(function () {
        if (send) { send.disabled = false; }
      });
    });
  }
})();
