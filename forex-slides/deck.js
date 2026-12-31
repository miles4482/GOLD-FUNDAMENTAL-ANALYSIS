(function () {
  const slideEl = document.getElementById("slide");
  const notesEl = document.getElementById("notes");
  const menuEl = document.getElementById("menu");
  const progressEl = document.getElementById("progress");
  const sessionEl = document.getElementById("session-label");
  let index = 0;

  function liveChart(symbol, interval) {
    const src = "https://s.tradingview.com/widgetembed/?symbol=" + encodeURIComponent(symbol)
      + "&interval=" + encodeURIComponent(interval)
      + "&hidesidetoolbar=0&symboledit=1&saveimage=0&toolbarbg=f4f1ea&theme=light&style=1&timezone=Etc%2FUTC&withdateranges=1&hideideas=1";
    return '<div class="live"><iframe title="Live chart ' + symbol + '" src="' + src + '" loading="lazy"></iframe></div>';
  }

  function render(slide) {
    const parts = [];
    if (slide.kicker) parts.push('<p class="kicker">' + slide.kicker + "</p>");
    parts.push(slide.level === "title" ? "<h1>" + slide.title + "</h1>" : "<h2>" + slide.title + "</h2>");
    if (slide.html) parts.push(slide.html);
    if (slide.image) {
      parts.push('<img class="chart" src="' + slide.image + '" alt="' + (slide.alt || slide.title) + '">');
      if (slide.caption) parts.push('<p class="caption">' + slide.caption + "</p>");
    }
    if (slide.live) {
      const href = "https://www.tradingview.com/chart/?symbol=" + encodeURIComponent(slide.live.symbol);
      parts.push(liveChart(slide.live.symbol, slide.live.interval));
      parts.push('<p class="caption">Live TradingView chart. <a href="' + href + '" target="_blank" rel="noopener">Open ' + slide.live.symbol + ' on TradingView</a> if the frame is slow to load. Captured class charts are from 31 December 2026, about 15:05 UTC.</p>');
    }
    slideEl.innerHTML = parts.join("");
    notesEl.innerHTML = "<strong>Speaker notes</strong>" + (slide.notes || "Walk the slide, then ask one student to restate the rule.");
    sessionEl.textContent = slide.session;
    progressEl.textContent = (index + 1) + " / " + SLIDES.length + " · " + slide.session;
  }

  function show(next) {
    index = Math.max(0, Math.min(SLIDES.length - 1, next));
    render(SLIDES[index]);
    menuEl.classList.remove("open");
    history.replaceState(null, "", "#" + (index + 1));
  }

  function buildMenu() {
    let html = "<h2>Contents</h2>";
    let last = "";
    SLIDES.forEach(function (slide, i) {
      if (slide.session !== last) {
        html += "<p class='kicker'>" + slide.session + "</p>";
        last = slide.session;
      }
      html += "<button type='button' data-i='" + i + "'>" + (i + 1) + ". " + slide.title + "</button>";
    });
    menuEl.innerHTML = html;
    menuEl.querySelectorAll("button").forEach(function (btn) {
      btn.addEventListener("click", function () { show(Number(btn.dataset.i)); });
    });
  }

  document.getElementById("prev").addEventListener("click", function () { show(index - 1); });
  document.getElementById("next").addEventListener("click", function () { show(index + 1); });
  document.getElementById("notes-btn").addEventListener("click", function () { notesEl.classList.toggle("open"); });
  document.getElementById("menu-btn").addEventListener("click", function () { menuEl.classList.toggle("open"); });

  document.addEventListener("keydown", function (event) {
    if (event.key === "ArrowRight" || event.key === "PageDown" || event.key === " ") { event.preventDefault(); show(index + 1); }
    if (event.key === "ArrowLeft" || event.key === "PageUp") { event.preventDefault(); show(index - 1); }
    if (event.key === "n" || event.key === "N") notesEl.classList.toggle("open");
    if (event.key === "m" || event.key === "M") menuEl.classList.toggle("open");
    if (event.key === "f" || event.key === "F") {
      if (!document.fullscreenElement) document.documentElement.requestFullscreen();
      else document.exitFullscreen();
    }
    if (event.key === "Home") show(0);
    if (event.key === "End") show(SLIDES.length - 1);
  });

  const fromHash = Number(location.hash.replace("#", ""));
  buildMenu();
  show(fromHash > 0 ? fromHash - 1 : 0);
})();
