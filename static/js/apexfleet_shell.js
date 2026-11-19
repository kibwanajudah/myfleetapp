(function () {
    function getMain() { return document.querySelector("main.main-content, main") || document.body; }

    function setNavCollapsed(c) {
        var nav = document.getElementById("nav"), btn = document.getElementById("sidebarToggle"), top = document.querySelector("header.topbar"), lay = document.querySelector(".app-layout"), main = document.querySelector("main.main-content");
        var w = window.innerWidth <= 768 ? "215px" : "245px";
        document.body.classList.toggle("sidebar-collapsed", c);
        if (nav) { nav.style.setProperty("display", c ? "none" : "flex", "important"); nav.style.setProperty("width", c ? "0px" : w, "important"); }
        if (top) { top.style.setProperty("left", c ? "0px" : w, "important"); top.style.setProperty("margin-left", c ? "0px" : w, "important"); top.style.setProperty("width", c ? "100%" : "calc(100% - " + w + ")", "important"); }
        if (lay) { lay.style.setProperty("margin-left", c ? "0px" : w, "important"); lay.style.setProperty("width", c ? "100%" : "calc(100% - " + w + ")", "important"); }
        if (main) { main.style.setProperty("width", "100%", "important"); if (c) main.style.setProperty("margin-left", "0px", "important"); else main.style.removeProperty("margin-left"); }
        if (btn) btn.textContent = c ? "»" : "«";
    }

    window.afToggleNav = function (e) {
        if (e) { e.preventDefault(); e.stopPropagation(); }
        var n = !document.body.classList.contains("sidebar-collapsed");
        setNavCollapsed(n);
        try { localStorage.setItem("af_nav_c", n ? "1" : "0"); } catch (err) {}
        return false;
    };

    function getNewUrl() {
        var p = window.location.pathname;
        var m = p.match(/^\/(module|procurement|workshops)\/([^\/]+)(?:\/|$)/);
        if (m) return "/" + m[1] + "/" + m[2] + "/new/";
        if (/^\/inspections(?:\/|$)/.test(p)) return "/inspections/new/";
        if (/^\/journeys(?:\/|$)/.test(p)) return "/journeys/new/";
        if (/\/certificates\/?$/.test(p)) return p;
        var a = document.querySelector("main a[href*='/new/']");
        return a ? a.getAttribute("href") : null;
    }

    function getUploadUrl() {
        var m = window.location.pathname.match(/^\/module\/([^\/]+)(?:\/|$)/);
        if (m) return "/module/" + m[1] + "/batch-upload/";
        var a = document.querySelector("main a[href*='batch-upload'], main a[href*='/upload']");
        return a ? a.getAttribute("href") : null;
    }

    window.afOpenNew = function (e) { if (e) e.preventDefault(); var u = getNewUrl(); if (u) window.location.href = u; };
    window.afOpenUpload = function (e) { if (e) e.preventDefault(); var u = getUploadUrl(); if (u) window.location.href = u; };

    function findForm() {
        return Array.prototype.slice.call(getMain().querySelectorAll("form")).find(function (f) {
            var m = (f.getAttribute("method") || "get").toLowerCase(), a = (f.getAttribute("action") || "").toLowerCase();
            return m === "post" && a.indexOf("logout") === -1 && a.indexOf("switch-org") === -1 && a.indexOf("/status/") === -1 && !f.querySelector("input[value='delete_preset']");
        }) || null;
    }

    function findDel() {
        if (document.body.dataset.allOrgs === "true") return null;
        var a = getMain().querySelector("a[href*='/delete/'], a[href*='/delete']");
        if (a) return { type: "link", href: a.getAttribute("href") };
        if (/\/delete\/?$/.test(window.location.pathname)) { var df = findForm(); if (df) return { type: "form", form: df }; }
        var m = window.location.pathname.match(/^(\/(?:module|procurement|workshops)\/[^\/]+\/(\d+))(?:\/edit)?\/?$/);
        return m ? { type: "link", href: m[1] + "/delete/" } : null;
    }

    function validateForm(form) {
        form.querySelectorAll(".af-val-banner, .af-inline-err").forEach(function (n) { n.remove(); });
        form.querySelectorAll(".af-field-invalid").forEach(function (n) { n.classList.remove("af-field-invalid"); });
        var errs = [], first = null;
        Array.prototype.slice.call(form.querySelectorAll("input, select, textarea")).forEach(function (el) {
            if (el.disabled || ["hidden", "submit", "button"].indexOf(el.type) !== -1) return;
            var lblEl = el.id ? document.querySelector("label[for='" + el.id + "']") : null;
            var lbl = lblEl ? lblEl.textContent.replace(/\*/g, "").trim() : (el.name || "Field");
            var val = (el.value || "").trim(), msg = "";
            if (el.hasAttribute("required") && !val) msg = lbl + " is required.";
            else if (val && el.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) msg = lbl + " must be a valid email.";
            else if (val && (el.type === "number" || /year|odometer|hours|cost|amount|qty|quantity|price/i.test(el.name || "")) && isNaN(Number(val))) msg = lbl + " must be a valid number.";
            else if (!el.checkValidity()) msg = lbl + ": " + el.validationMessage;
            if (msg) {
                errs.push(msg); el.classList.add("af-field-invalid");
                var sp = document.createElement("span"); sp.className = "af-inline-err"; sp.textContent = msg; el.parentNode.appendChild(sp);
                if (!first) first = el;
            }
        });
        if (errs.length) {
            var b = document.createElement("div"); b.className = "af-val-banner";
            b.innerHTML = "Please fix these errors before saving:<ul>" + errs.map(function (e) { return "<li>" + e.replace(/</g, "&lt;") + "</li>"; }).join("") + "</ul>";
            form.insertBefore(b, form.firstChild);
            if (first) { first.focus(); first.scrollIntoView({ behavior: "smooth", block: "center" }); }
            return false;
        }
        return true;
    }

    window.afSaveForm = function (e) { if (e) e.preventDefault(); var f = findForm(); if (f && validateForm(f)) HTMLFormElement.prototype.submit.call(f); };
    window.afDeleteRecord = function (e) { if (e) e.preventDefault(); var d = findDel(); if (!d) return; if (d.type === "link") window.location.href = d.href; else HTMLFormElement.prototype.submit.call(d.form); };

    window.afGetDataRows = function () {
        var m = getMain(), tbls = m.querySelectorAll("table"), rows = [];
        if (tbls.length) {
            tbls.forEach(function (t) { t.querySelectorAll("tr").forEach(function (tr) {
                if (tr.style.display === "none") return;
                var v = Array.prototype.slice.call(tr.querySelectorAll("th,td")).map(function (c) { return c.innerText.replace(/\s+/g, " ").trim(); }).filter(function (x) { return x && !/^(actions|view edit|no records.*)$/i.test(x); });
                if (v.length > 1) rows.push(v);
            }); });
        }
        return rows.length > 1 ? rows : [];
    };

    window.afExportExcel = function () {
        var cm = document.getElementById("afContextMenu"); if (cm) cm.style.display = "none";
        var rows = window.afGetDataRows(); if (!rows.length) return;
        var html = '<html xmlns:x="urn:schemas-microsoft-com:office:excel"><head><meta charset="utf-8"></head><body><table border="1">' + rows.map(function (r, i) { return "<tr>" + r.map(function (c) { return "<" + (i === 0 ? "th" : "td") + ">" + String(c).replace(/</g, "&lt;") + "</" + (i === 0 ? "th" : "td") + ">"; }).join("") + "</tr>"; }).join("") + '</table></body></html>';
        var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([html], { type: "application/vnd.ms-excel" })); a.download = "ApexFleet_Export_" + new Date().toISOString().slice(0, 10) + ".xls"; a.click();
    };

    document.addEventListener("DOMContentLoaded", function () {
        try { setNavCollapsed(localStorage.getItem("af_nav_c") === "1"); } catch (err) { setNavCollapsed(false); }

        var nb = document.getElementById("hdrNewBtn"), nu = getNewUrl();
        if (nb) { if (nu) { nb.href = nu; nb.classList.add("is-active"); nb.classList.remove("is-disabled"); } else { nb.classList.add("is-disabled"); nb.classList.remove("is-active"); } }

        var ub = document.getElementById("hdrUploadBtn"), uu = getUploadUrl();
        if (ub) { if (uu) { ub.href = uu; ub.classList.add("is-active"); ub.classList.remove("is-disabled"); } else { ub.classList.add("is-disabled"); ub.classList.remove("is-active"); } }

        var sb = document.getElementById("hdrSaveBtn"), f = findForm();
        if (sb) {
            sb.disabled = true; sb.classList.add("is-disabled"); sb.classList.remove("is-active");
            if (f) {
                var snap = function () { return Array.prototype.slice.call(f.elements).map(function (el) { return el.name + "=" + (el.type === "checkbox" || el.type === "radio" ? el.checked : el.value); }).join("&"); };
                var init = snap();
                var onEdit = function () {
                    var populated = Array.prototype.slice.call(f.elements).some(function (el) { return el.name && !el.disabled && ["hidden", "submit", "button"].indexOf(el.type) === -1 && (el.type === "checkbox" || el.type === "radio" ? el.checked : (el.value || "").trim().length > 0); });
                    var active = (snap() !== init) && populated;
                    sb.disabled = !active;
                    sb.classList.toggle("is-active", active);
                    sb.classList.toggle("is-disabled", !active);
                };
                f.addEventListener("input", onEdit);
                f.addEventListener("change", onEdit);
                sb.onclick = window.afSaveForm;
                f.setAttribute("novalidate", "novalidate");
                f.addEventListener("submit", function (ev) { if (!validateForm(f)) { ev.preventDefault(); ev.stopPropagation(); } });
            }
        }

        var db = document.getElementById("hdrDeleteBtn"), d = findDel();
if (db && d) { if (d.type === "link") db.href = d.href; db.classList.remove("is-disabled"); db.classList.add("is-active"); db.onclick = window.afDeleteRecord; }
var cm = document.getElementById("afContextMenu");
document.addEventListener("contextmenu", function (e) {
if (!cm || e.target.closest("input, textarea, select")) return;
if (window.afGetDataRows().length > 1) { e.preventDefault(); cm.style.display = "block"; cm.style.left = Math.min(e.clientX, window.innerWidth - 225) + "px"; cm.style.top = Math.min(e.clientY, window.innerHeight - 60) + "px"; }
else cm.style.display = "none";
});
document.addEventListener("click", function (e) { if (cm && !cm.contains(e.target)) cm.style.display = "none"; });
});
})();
