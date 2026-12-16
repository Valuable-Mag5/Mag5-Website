// MAG5 website: motion that follows the scroll (GSAP and its ScrollTrigger, both in js/vendor).
// Only on pages with "motion: on" in the comment at their top. The still and the hover parts are in css/motion.css.
//
// GSAP is fetched by this script after the page is there, and not at all for a visitor who has asked for less
// motion or who saves data. If it does not arrive, the plain appear-on-scroll of mag5.js stays in place.
//
// To keep phones fast: what appears once is noticed by the browser's own observer, so the page is never measured
// for it; ScrollTrigger is used only where a movement is tied to the scroll; and the setting up is cut into small
// pieces with a pause between them. What is already in view when this script is ready is left as it is.
(function () {
  "use strict";

  var still = window.matchMedia("(prefers-reduced-motion: reduce)");
  var saving = navigator.connection && navigator.connection.saveData;
  if (still.matches || saving || !window.IntersectionObserver) { return; }

  var here = document.currentScript.src;
  var fetchScript = function (name, then) {
    var s = document.createElement("script");
    s.src = new URL("vendor/" + name, here).href;
    s.onload = then;
    document.head.appendChild(s);
  };
  var begin = function () {
    fetchScript("gsap.min.js", function () {
      fetchScript("ScrollTrigger.min.js", function () { window.setTimeout(start, 0); });
    });
  };
  if (document.readyState === "complete") { begin(); } else { window.addEventListener("load", begin); }

  var all = function (what, inside) { return Array.prototype.slice.call((inside || document).querySelectorAll(what)); };

  // every word of a heading in its own span; the text and the spaces between the words stay as they are
  function words(h) {
    if (!h.querySelector(".w")) {
      var text = h.textContent;
      h.textContent = "";
      text.split(/(\s+)/).forEach(function (part) {
        if (!part.trim()) { h.appendChild(document.createTextNode(part)); return; }
        var w = document.createElement("span");
        w.className = "w";
        w.textContent = part;
        h.appendChild(w);
      });
    }
    return all(".w", h);
  }

  function start() {
    var gsap = window.gsap;
    var ScrollTrigger = window.ScrollTrigger;
    if (!gsap || !ScrollTrigger || still.matches) { return; }
    gsap.registerPlugin(ScrollTrigger);

    var light = document.createElement("div");
    light.className = "atmos";
    light.setAttribute("aria-hidden", "true");
    light.innerHTML = "<i></i><i></i>";
    document.body.insertBefore(light, document.body.firstChild);
    document.documentElement.classList.add("motion-on");

    var own = "opacity,transform,transition,clipPath,--rule,--drawn";
    var seen = new WeakSet();               // what has appeared once stays, also when a phone is turned
    var mm = gsap.matchMedia();
    mm.add({
      wide: "(min-width: 901px) and (prefers-reduced-motion: no-preference)",
      small: "(max-width: 900px) and (prefers-reduced-motion: no-preference)"
    }, function (context) {
      var wide = context.conditions.wide;
      var far = wide ? 30 : 18;             // how far a thing travels when it appears, in px
      var hidden = [];                      // everything that was given a hidden state here
      var watchers = [];
      var jobs = [];
      var over = false;
      var inView = function (el) {
        var r = el.getBoundingClientRect();
        return r.top < window.innerHeight && r.bottom > 0;
      };

      var hide = function (el, look) {
        Object.keys(look).forEach(function (k) { el.style.setProperty(k, look[k]); });
        hidden.push(el);
      };
      // "ready" hides an element while it is out of sight; "show" gets those that come into view, a row at a time
      var waiting = function (els, ready, show) {
        els = els.filter(function (el) { return !seen.has(el); });
        if (!els.length) { return; }
        var armed = new WeakSet();
        var eye = new IntersectionObserver(function (entries) {
          var now = [];
          entries.forEach(function (en) {
            var el = en.target;
            if (en.isIntersecting) {
              eye.unobserve(el);
              seen.add(el);
              if (armed.has(el)) { now.push(el); }
            } else if (!armed.has(el)) {
              armed.add(el);
              ready(el);
            }
          });
          if (now.length) { show(now, Math.min(.1, .5 / now.length)); }
        }, { rootMargin: "0px 0px -10% 0px" });
        els.forEach(function (el) { eye.observe(el); });
        watchers.push(eye);
      };
      // "transition: none" while GSAP moves a thing, or the hover transitions would fight with it
      var below = { opacity: "0", transform: "translateY(" + far + "px)", transition: "none" };
      var rise = function (what, length) {
        waiting(all(what), function (el) { hide(el, below); }, function (now, gap) {
          gsap.to(now, { opacity: 1, y: 0, duration: length || .8, ease: "power3.out", stagger: gap, clearProps: own });
        });
      };

      // ---- the texts beside and under a heading: gold line, small label, then the rest in steps
      jobs.push(function () {
        waiting(all("main > section:not(.hero) .eyebrow"), function (el) { hide(el, { opacity: "0", "--rule": "0" }); }, function (now) {
          gsap.to(now, { opacity: 1, duration: .5, clearProps: "opacity" });
          gsap.to(now, { "--rule": 1, duration: .9, ease: "power3.inOut", clearProps: "--rule" });
        });
        rise(".head > p, .head > .more, .split > .rise > .product-mark, .split > .rise > p:not(.eyebrow), .split > .rise > h3, .split > .rise > .more, " +
             ".faq-layout > :first-child > p:not(.eyebrow), .faq-layout > :first-child > .btn, .cta p, .cta .btn");
        rise(".ticks li, .stats li, .reach li", .6);
        rise(".form");
        // the rows of a specification only fade: moving a table row is not safe in every browser
        waiting(all(".spec tr"), function (el) { hide(el, { opacity: "0", transition: "none" }); }, function (now, gap) {
          gsap.to(now, { opacity: 1, duration: .6, ease: "power1.out", stagger: gap, clearProps: own });
        });
      });

      // ---- The shift, row by row: the icon is drawn, then the conventional range, then the MAG5 range
      jobs.push(function () {
        rise(".shift", .6);
        waiting(all(".shift-row"), function (row) {
          all("svg > *", row).forEach(function (line) { line.setAttribute("pathLength", "1"); });
          all(".shift-topic, .shift-cell.them", row).forEach(function (el) { hide(el, { opacity: "0" }); });
          hide(row.querySelector(".shift-cell.ours"), { "clip-path": "inset(0% 100% 0% 0%)" });
        }, function (now, gap) {
          now.forEach(function (row, i) {
            gsap.timeline({ delay: i * gap * 1.6 })
              .to(row.querySelector(".shift-topic"), { opacity: 1, duration: .4, clearProps: own }, 0)
              .fromTo(all("svg > *", row), { strokeDasharray: "1 1", strokeDashoffset: 1 },
                { strokeDashoffset: 0, duration: .9, ease: "power2.inOut", stagger: .12, clearProps: "strokeDasharray,strokeDashoffset" }, 0)
              .to(row.querySelector(".shift-cell.them"), { opacity: 1, duration: .5, clearProps: own }, .2)
              .to(row.querySelector(".shift-cell.ours"), { clipPath: "inset(0% 0% 0% 0%)", duration: .8, ease: "power3.inOut", clearProps: own }, .4);
          });
        });
      });

      // ---- cards and boxes
      jobs.push(function () {
        waiting(all(".card"), function (card) {
          hide(card, below);
          all(".card-body > *", card).forEach(function (el) { hide(el, { opacity: "0", transform: "translateY(12px)", transition: "none" }); });
          hide(card.querySelector(".card-pic img, .card-fig b"), { transform: "scale(1.14)", transition: "none" });
        }, function (now, gap) {
          gsap.to(now, { opacity: 1, y: 0, duration: .8, ease: "power3.out", stagger: gap, clearProps: own });
          now.forEach(function (card, i) {
            gsap.to(card.querySelector(".card-pic img, .card-fig b"),
              { scale: 1, duration: 1.3, delay: i * gap, ease: "power3.out", clearProps: own });
            gsap.to(all(".card-body > *", card),
              { opacity: 1, y: 0, duration: .6, delay: .2 + i * gap, ease: "power2.out", stagger: .07, clearProps: own });
          });
        });
      });
      jobs.push(function () {
        rise(".photo-card, .cell, .deploy-item, .options > div, .faq details");
        rise(".options li", .5);
        waiting(all(".certs"), function (el) { hide(el, { opacity: "0" }); }, function (now) {
          gsap.to(now, { opacity: 1, duration: .5, clearProps: own });
        });
        waiting(all(".certs li"), function (el) { hide(el, { opacity: "0", transition: "none" }); }, function (now, gap) {
          gsap.to(now, { opacity: 1, duration: .7, delay: .15, ease: "power1.out", stagger: gap, clearProps: own });
        });
      });

      // ---- pictures open from the top down, inside their frame
      jobs.push(function () {
        var inner = function (el) { return el.querySelector(".frame, img, video"); };
        waiting(all(".pic, .slideshow, .wide-photo, .shots a, .media-row figure, .app-row figure"), function (el) {
          hide(inner(el), { "clip-path": "inset(0% 0% 100% 0%)", transition: "none" });
        }, function (now, gap) {
          now.forEach(function (el, i) {
            gsap.to(inner(el), { clipPath: "inset(0% 0% 0% 0%)", duration: 1.1, delay: i * gap, ease: "power3.inOut", clearProps: "clipPath,transition" });
          });
        });
      });

      // ---- large headings: the words fill in one after another, tied to the scroll. A heading that is in view
      //      already (the first one, under a low page top) stays as it is: it must not turn pale while it is read
      jobs.push(function () { all("main > section:not(.hero) h2").forEach(words); });
      all("main > section:not(.hero) h2").forEach(function (h) {
        jobs.push(function () {
          if (inView(h)) { return; }
          var w = words(h);
          var line = gsap.timeline({
            scrollTrigger: { trigger: h, start: "clamp(top 94%)", end: wide ? "clamp(top 58%)" : "clamp(top 66%)", scrub: .5 }
          });
          line.fromTo(w, { opacity: .16 }, { opacity: 1, duration: 1, ease: "none", stagger: .45 }, 0);
          // "The traditional firing range is fixed." stands still; "The mission is not." moves
          if (h.classList.contains("settles")) {
            var stop = w.findIndex(function (x) { return /\.$/.test(x.textContent); });
            line.fromTo(w.slice(stop + 1), { x: wide ? 90 : 28 }, { x: 0, duration: line.duration(), ease: "power2.out" }, 0);
          }
        });
      });

      // ---- the four steps: on a wide screen the line is drawn by the scroll and each step comes when it is reached
      jobs.push(function () {
        var steps = document.querySelector(".steps");
        if (!steps || (wide && inView(steps))) { return; }
        if (wide) {
          var li = all("li", steps);
          var run = gsap.timeline({ scrollTrigger: { trigger: steps, start: "clamp(top 86%)", end: "clamp(top 48%)", scrub: .5 } });
          run.fromTo(steps, { "--drawn": 0 }, { "--drawn": 1, duration: li.length, ease: "none" }, 0);
          li.forEach(function (one, i) {
            run.fromTo(one, { opacity: .12, "--dot": 0 }, { opacity: 1, "--dot": 1, duration: .8, ease: "power1.out" }, i);
          });
        } else {
          waiting([steps], function (el) { hide(el, { "--drawn": "0" }); }, function (now) {
            gsap.to(now, { "--drawn": 1, duration: 1.2, ease: "power2.inOut", clearProps: "--drawn" });
          });
          rise(".steps li");
        }
      });

      // ---- only on a wide screen: the top of the page gives way in layers, and two slow movements with the scroll
      if (wide) {
        jobs.push(function () {
          var hero = document.querySelector(".hero, .page-hero");
          if (!hero) { return; }
          var behind = hero.querySelector(".hero-slides") || hero.querySelector(".hero-bg");
          if (behind) {
            gsap.fromTo(behind, { yPercent: 0 }, { yPercent: 14, ease: "none",
              scrollTrigger: { trigger: hero, start: "top top", end: "bottom top", scrub: true } });
          }
          all(".wide-photo").forEach(function (photo) {
            if (inView(photo)) { return; }
            gsap.fromTo(photo.querySelector("img"), { scale: 1.07 }, { scale: 1, ease: "none",
              scrollTrigger: { trigger: photo, start: "top bottom", end: "top 25%", scrub: .6 } });
          });
          gsap.fromTo(light, { y: 0 }, { y: -120, ease: "none", scrollTrigger: { start: 0, end: "max", scrub: 1 } });
          // the heading may still be arriving (css/motion.css): GSAP takes it over only when it stands in its place
          var lines = all(".hero h1 > *, .page-hero h1");
          Promise.all(lines.map(function (one) {
            return Promise.all((one.getAnimations ? one.getAnimations() : []).map(function (a) { return a.finished; }));
          })).then(function () {
            if (over) { return; }
            context.add(function () {
              var top = gsap.timeline({ scrollTrigger: { trigger: hero, start: "top top", end: "bottom 25%", scrub: .4 } });
              lines.forEach(function (one, i) {
                top.fromTo(one, { x: 0, opacity: 1 }, { x: 26 * (i + 1), opacity: .2, duration: 1, ease: "power1.in" }, 0);
              });
            });
          }).catch(function () {});
        });
      }

      // one piece, then a pause in which the browser can answer the visitor
      var next = function () {
        if (over || !jobs.length) { return; }
        context.add(jobs.shift());
        window.setTimeout(next, 0);
      };
      next();

      return function () {                  // the window was resized over the limit, or the visitor now wants less motion
        over = true;
        watchers.forEach(function (eye) { eye.disconnect(); });
        gsap.killTweensOf(hidden);
        gsap.set(hidden, { clearProps: own });
      };
    });

    // ---- the picture of a card leans a little towards the pointer
    if (window.matchMedia("(hover: hover)").matches) {
      all(".card").forEach(function (card) {
        var im = card.querySelector(".card-pic img");
        if (!im) { return; }
        card.addEventListener("pointermove", function (e) {
          var r = card.getBoundingClientRect();
          im.style.setProperty("--mx", ((e.clientX - r.left) / r.width - .5) * 12 + "px");
          im.style.setProperty("--my", ((e.clientY - r.top) / r.height - .5) * 10 + "px");
        }, { passive: true });
      });
    }

    // the page changes height: a question is opened, the gallery is filtered, a picture arrives
    if (window.ResizeObserver) {
      var tall = document.body.offsetHeight;
      var soon = null;
      new ResizeObserver(function () {
        if (document.body.offsetHeight === tall) { return; }
        tall = document.body.offsetHeight;
        window.clearTimeout(soon);
        soon = window.setTimeout(function () { ScrollTrigger.refresh(); }, 200);
      }).observe(document.body);
    }
    // on paper everything is shown
    window.addEventListener("beforeprint", function () { mm.revert(); });
    still.addEventListener("change", function () { if (still.matches) { light.remove(); } });
  }
})();
