(function () {
    "use strict";

    const art = document.querySelector("[data-fourier]");
    if (!art) return;

    const orbitGroup = art.querySelector(".orbits");
    const vectorGroup = art.querySelector(".vectors");
    const orbits = Array.from(art.querySelectorAll(".orbit"));
    const vectors = Array.from(art.querySelectorAll(".vector"));
    const tip = art.querySelector(".vector-tip");
    const bridge = art.querySelector(".wave-bridge");
    const link = art.querySelector(".wave-link");
    const trace = art.querySelector(".wave-trace");
    const toggle = art.querySelector(".animation-toggle");
    const slider = art.querySelector("#harmonic-n");
    const control = art.querySelector(".harmonic-control");
    const count = art.querySelector(".harmonic-count");
    const output = control.querySelector("output");
    const limit = art.querySelector(".math-limit");
    const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
    const circleScale = 46;
    const waveScale = 46;
    const span = 159 * 0.05;
    const samples = 1024;
    const maxVisible = 15;
    const values = new Float64Array(samples);
    const coefficients = [];
    let harmonics = Number(slider.value);
    let infinite = false;
    let phase = 0.7;
    let playing = !motion.matches;
    let visible = true;
    let previous = null;
    let frame = null;

    function setAttributes(element, attributes) {
        Object.entries(attributes).forEach(([key, value]) => element.setAttribute(key, value));
    }

    // Cache the wave offsets once. Changing N then only selects existing terms.
    for (let n = 0; n < maxVisible; n++) {
        const k = 2 * n + 1;
        const cosOffset = new Float64Array(samples);
        const sinOffset = new Float64Array(samples);
        for (let i = 0; i < samples; i++) {
            cosOffset[i] = Math.cos(k * span * i / (samples - 1));
            sinOffset[i] = Math.sin(k * span * i / (samples - 1));
        }
        coefficients.push({k, weight: 4 / (Math.PI * k), cosOffset, sinOffset});
    }

    for (let n = orbits.length; n < maxVisible; n++) {
        const orbit = document.createElementNS("http://www.w3.org/2000/svg", "circle");
        const vector = document.createElementNS("http://www.w3.org/2000/svg", "line");
        orbit.setAttribute("class", "orbit");
        vector.setAttribute("class", "vector");
        orbitGroup.appendChild(orbit);
        vectorGroup.appendChild(vector);
        orbits.push(orbit);
        vectors.push(vector);
    }

    function setLimit(infinite) {
        const ns = "http://www.w3.org/1998/Math/MathML";
        const symbols = infinite ? [["mo", "∞"]] : [["mi", "N"], ["mo", "−"], ["mn", "1"]];
        limit.replaceChildren(...symbols.map(([tag, value]) => {
            const element = document.createElementNS(ns, tag);
            element.textContent = value;
            return element;
        }));
    }

    function updateHarmonics() {
        infinite = Number(slider.value) === 16;
        harmonics = infinite ? maxVisible : Number(slider.value);
        const label = infinite ? "∞" : String(harmonics);
        count.textContent = label;
        output.value = label;
        slider.setAttribute("aria-valuetext", label);
        setLimit(infinite);
        for (let n = 0; n < maxVisible; n++) {
            const display = n < Math.min(harmonics, maxVisible) ? "" : "none";
            orbits[n].style.display = display;
            vectors[n].style.display = display;
        }
        draw();
    }

    function squareWavePath() {
        const start = phase;
        const end = start - span;
        const level = t => Math.sin(t) >= 0 ? 115 - waveScale : 115 + waveScale;
        let y = level(start - 1e-9);
        let path = "M304," + y;
        for (let k = Math.floor(start / Math.PI); k * Math.PI > end; k--) {
            const crossing = k * Math.PI;
            if (crossing >= start - 1e-9) continue;
            const x = 304 + 204 * (start - crossing) / span;
            path += "H" + x.toFixed(2);
            y = y === 115 - waveScale ? 115 + waveScale : 115 - waveScale;
            path += "V" + y;
        }
        return path + "H508";
    }

    function draw() {
        let x = 146;
        let y = 115;
        for (let n = 0; n < Math.min(harmonics, maxVisible); n++) {
            const k = 2 * n + 1;
            const radius = circleScale * 4 / (Math.PI * k);
            const nx = x + radius * Math.cos(k * phase);
            const ny = y - radius * Math.sin(k * phase);
            setAttributes(orbits[n], {cx: x, cy: y, r: radius});
            setAttributes(vectors[n], {x1: x, y1: y, x2: nx, y2: ny});
            x = nx;
            y = ny;
        }
        setAttributes(tip, {cx: x, cy: y});
        if (infinite) {
            const level = Math.sin(phase - 1e-9) >= 0 ? 115 - waveScale : 115 + waveScale;
            setAttributes(link, {x1: x, x2: x, y1: y, y2: level});
            setAttributes(bridge, {x1: x, y1: level, y2: level});
            trace.setAttribute("d", squareWavePath());
            return;
        }
        values.fill(0);
        let currentValue = 0;
        for (let n = 0; n < harmonics; n++) {
            const {k, weight, cosOffset, sinOffset} = coefficients[n];
            const sinPhase = weight * Math.sin(k * phase);
            const cosPhase = weight * Math.cos(k * phase);
            currentValue += sinPhase;
            for (let i = 0; i < samples; i++) {
                values[i] += sinPhase * cosOffset[i] - cosPhase * sinOffset[i];
            }
        }
        setAttributes(link, {x1: x, x2: x, y1: y, y2: y});
        setAttributes(bridge, {x1: x, y1: y, y2: y});
        const points = Array.from(values, (value, i) =>
            (i ? "L" : "M") + (304 + i * 204 / (samples - 1)).toFixed(2)
            + "," + (115 - waveScale * value).toFixed(2));
        trace.setAttribute("d", points.join(" "));
    }

    function tick(time) {
        frame = null;
        if (!playing || !visible || document.hidden) {
            previous = null;
            return;
        }
        if (previous !== null) phase = (phase + Math.min(time - previous, 50) * 0.0015) % (2 * Math.PI);
        previous = time;
        draw();
        frame = requestAnimationFrame(tick);
    }

    function sync() {
        toggle.textContent = playing ? toggle.dataset.pause : toggle.dataset.play;
        if (playing && visible && !document.hidden) {
            if (frame === null) frame = requestAnimationFrame(tick);
        } else {
            if (frame !== null) cancelAnimationFrame(frame);
            frame = null;
            previous = null;
        }
    }

    control.hidden = false;
    toggle.hidden = false;
    slider.addEventListener("input", updateHarmonics);
    toggle.addEventListener("click", () => {
        playing = !playing;
        sync();
    });
    motion.addEventListener("change", () => {
        playing = !motion.matches;
        sync();
    });
    document.addEventListener("visibilitychange", sync);
    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver(([entry]) => {
            visible = entry.isIntersecting;
            sync();
        });
        observer.observe(art);
    }
    updateHarmonics();
    sync();
})();
