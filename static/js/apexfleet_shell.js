(function () {
    "use strict";

    function isAllOrgs() {
        return !!(document.body && document.body.dataset.allOrgs === "true");
    }

    var UPLOAD_MODULES = [
        "vehicle", "driver", "defect", "maintenance", "workorder",
        "customer", "order", "fuel", "item", "movement"
    ];

    function getMain() {
        return document.querySelector("main.main-content, main") || document.body;
    }

    function isControl(el) {
        return !!el && /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName);
    }

    function setNavCollapsed(collapsed) {
        var nav = document.getElementById("nav");
        var button = document.getElementById("sidebarToggle");
        var topbar = document.querySelector("header.topbar");
        var layout = document.querySelector(".app-layout");
        var main = document.querySelector("main.main-content");
        var width = window.innerWidth <= 768 ? "215px" : "245px";

        document.body.classList.toggle("sidebar-collapsed", collapsed);

        if (nav) {
            nav.style.setProperty("display", collapsed ? "none" : "flex", "important");
            nav.style.setProperty("width", collapsed ? "0px" : width, "important");
        }

        if (topbar) {
            topbar.style.setProperty("left", collapsed ? "0px" : width, "important");
            topbar.style.setProperty("margin-left", collapsed ? "0px" : width, "important");
            topbar.style.setProperty(
                "width",
                collapsed ? "100%" : "calc(100% - " + width + ")",
                "important"
            );
        }

        if (layout) {
            layout.style.setProperty("margin-left", collapsed ? "0px" : width, "important");
            layout.style.setProperty(
                "width",
                collapsed ? "100%" : "calc(100% - " + width + ")",
                "important"
            );
        }

        if (main) {
            main.style.setProperty("width", "100%", "important");

            if (collapsed) {
                main.style.setProperty("margin-left", "0px", "important");
            } else {
                main.style.removeProperty("margin-left");
            }
        }

        if (button) {
            button.textContent = collapsed ? "»" : "«";
            button.setAttribute("aria-expanded", collapsed ? "false" : "true");
        }
    }

    window.afToggleNav = function (event) {
        if (event) {
            event.preventDefault();
            event.stopPropagation();
        }

        var collapsed = !document.body.classList.contains("sidebar-collapsed");

        setNavCollapsed(collapsed);

        try {
            window.localStorage.setItem("af_nav_c", collapsed ? "1" : "0");
        } catch (ignore) {}

        return false;
    };

    function findPageLink(selector) {
        var link = getMain().querySelector(selector);
        return link ? link.getAttribute("href") : null;
    }

    function getNewUrl() {
        var path = window.location.pathname;
        var match = path.match(/^\/(module|procurement|workshops)\/([^/]+)(?:\/|$)/);

        if (match) {
            return "/" + match[1] + "/" + match[2] + "/new/";
        }

        if (/^\/inspections(?:\/|$)/.test(path)) {
            return "/inspections/new/";
        }

        if (/^\/journeys(?:\/|$)/.test(path)) {
            return "/journeys/new/";
        }

        return findPageLink("a[href*='/new/']");
    }

    function getUploadUrl() {
        var pathMatch = window.location.pathname.match(/^\/module\/([^/]+)(?:\/|$)/);

        if (pathMatch && UPLOAD_MODULES.indexOf(pathMatch[1]) !== -1) {
            return "/module/" + pathMatch[1] + "/batch-upload/";
        }

        return findPageLink("a[href*='batch-upload'], a[href*='/upload']");
    }

    function configureNavigationAction(element, url, handler) {
        if (!element) return;

        if (!url && element.tagName === "A") {
            var existingHref = element.getAttribute("href");

            if (existingHref && existingHref !== "#") {
                url = existingHref;
            }
        }

        var enabled = !!url && !isAllOrgs() && !element.disabled;

        element.classList.toggle("is-active", enabled);
        element.classList.toggle("is-disabled", !enabled);
        element.setAttribute("aria-disabled", enabled ? "false" : "true");

        if (element.tagName === "A") {
            if (enabled) {
                element.setAttribute("href", url);
            } else {
                element.removeAttribute("href");
            }
        } else {
            element.disabled = !enabled;
            element.onclick = enabled ? handler : null;
        }
    }

    window.afOpenNew = function (event) {
        if (event) event.preventDefault();

        var url = getNewUrl();

        if (url && !isAllOrgs()) {
            window.location.href = url;
        }
    };

    window.afOpenUpload = function (event) {
        if (event) event.preventDefault();

        var url = getUploadUrl();

        if (url && !isAllOrgs()) {
            window.location.href = url;
        }
    };

    function findForm() {
        var forms = Array.prototype.slice.call(
            getMain().querySelectorAll("form")
        );

        return forms.find(function (form) {
            var method = (form.getAttribute("method") || "get").toLowerCase();
            var action = (form.getAttribute("action") || window.location.pathname).toLowerCase();

            var hasEditableField = form.querySelector(
                "input:not([type='hidden']):not([type='submit']):not([type='button']), textarea, select"
            );

            return method === "post" &&
                action.indexOf("logout") === -1 &&
                action.indexOf("switch-org") === -1 &&
                action.indexOf("/status/") === -1 &&
                action.indexOf("/delete") === -1 &&
                action.indexOf("batch-upload") === -1 &&
                !form.hasAttribute("data-af-ignore") &&
                !form.querySelector("input[value='delete_preset']") &&
                !!hasEditableField;
        });
    }

    function getFieldLabel(field) {
        if (field.id) {
            var labels = document.getElementsByTagName("label");

            for (var i = 0; i < labels.length; i += 1) {
                if (labels[i].htmlFor === field.id) {
                    return labels[i].textContent.replace(/\*/g, "").trim();
                }
            }
        }

        return field.name || "Field";
    }

    function removeFieldError(field) {
        var parent = field.parentElement;

        if (!parent) return;

        var oldError = parent.querySelector(":scope > .af-inline-err");

        if (oldError) oldError.remove();
    }

    function checkSingleField(field, showRequired) {
        if (!isControl(field) || field.disabled) return "";

        var type = (field.type || "").toLowerCase();

        if (["hidden", "submit", "button", "reset", "image"].indexOf(type) !== -1) {
            return "";
        }

        var label = getFieldLabel(field);
        var value = typeof field.value === "string" ? field.value.trim() : "";
        var message = "";

        if (showRequired && field.required) {
            if (type === "checkbox" && !field.checked) {
                message = label + " is required.";
            } else if (type === "radio") {
                var group = field.form
                    ? Array.prototype.filter.call(field.form.elements, function (item) {
                        return item.type === "radio" && item.name === field.name;
                    })
                    : [];

                var checked = group.some(function (item) {
                    return item.checked;
                });

                var firstRequiredRadio = group.find(function (item) {
                    return item.required;
                });

                if (!checked && firstRequiredRadio === field) {
                    message = label + " is required.";
                }
            } else if (!value) {
                message = label + " is required.";
            }
        }

        if (!message && value && type === "email" &&
            !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
            message = label + " must be a valid email address.";
        }

        if (!message && value &&
            (type === "number" || /year|odometer|hours|cost|amount|qty|quantity|price/i.test(field.name || ""))) {

            if (isNaN(Number(value))) {
                message = label + " must be a valid number.";
            } else if (/year/i.test(field.name || "") &&
                (Number(value) < 1950 || Number(value) > 2100)) {
                message = label + " must be between 1950 and 2100.";
            } else if (Number(value) < 0) {
                message = label + " cannot be negative.";
            }
        }

        if (!message && value &&
            typeof field.checkValidity === "function" &&
            !field.checkValidity()) {
            message = label + ": " + field.validationMessage;
        }

        removeFieldError(field);
        field.classList.toggle("af-field-invalid", !!message);

        if (message && field.parentElement) {
            var error = document.createElement("span");
            error.className = "af-inline-err";
            error.textContent = message;
            field.parentElement.appendChild(error);
        }

        return message;
    }

    function validateForm(form) {
        var oldBanner = form.querySelector(".af-val-banner");

        if (oldBanner) oldBanner.remove();

        var errors = [];
        var firstInvalid = null;

        Array.prototype.forEach.call(form.elements, function (field) {
            var message = checkSingleField(field, true);

            if (message) {
                errors.push(message);

                if (!firstInvalid) firstInvalid = field;
            }
        });

        if (errors.length) {
            var banner = document.createElement("div");
            banner.className = "af-val-banner";

            var heading = document.createElement("p");
            heading.textContent = "Please fix these errors before saving:";

            var list = document.createElement("ul");

            errors.forEach(function (message) {
                var item = document.createElement("li");
                item.textContent = message;
                list.appendChild(item);
            });

            banner.appendChild(heading);
            banner.appendChild(list);
            form.insertBefore(banner, form.firstChild);

            if (firstInvalid && typeof firstInvalid.focus === "function") {
                firstInvalid.focus();
                firstInvalid.scrollIntoView({
                    behavior: "smooth",
                    block: "center"
                });
            }

            return false;
        }

        return true;
    }

    window.afSaveForm = function (event) {
        if (event) {
            event.preventDefault();
            event.stopPropagation();
        }

        var form = findForm();

        if (!form || !validateForm(form)) return false;

        if (typeof form.requestSubmit === "function") {
            form.requestSubmit();
        } else {
            HTMLFormElement.prototype.submit.call(form);
        }

        return false;
    };

    function findDeleteAction() {
        if (isAllOrgs()) return null;

        var path = window.location.pathname;

        if (/\/delete\/?$/.test(path)) {
            var deleteForm = getMain().querySelector(
                "form[method='post'], form[method='POST']"
            );

            if (deleteForm) {
                return { type: "form", form: deleteForm };
            }

            return null;
        }

        var match = path.match(
            /^(\/(?:module|procurement|workshops)\/[^/]+\/\d+)(?:\/edit)?\/?$/
        );

        if (match) {
            return { type: "link", href: match[1] + "/delete/" };
        }

        var links = Array.prototype.slice.call(
            getMain().querySelectorAll("a[href*='/delete/'], a[href$='/delete']")
        );

        var safeLink = links.find(function (link) {
            return !link.closest("tr") && !link.closest("table");
        });

        return safeLink
            ? { type: "link", href: safeLink.getAttribute("href") }
            : null;
    }

    window.afDeleteRecord = function (event) {
        if (event) {
            event.preventDefault();
            event.stopPropagation();
        }

        var action = findDeleteAction();

        if (!action) return false;

        if (!window.confirm("Are you sure you want to delete this record?")) {
            return false;
        }

        if (action.type === "link") {
            window.location.href = action.href;
        } else if (action.type === "form") {
            if (typeof action.form.requestSubmit === "function") {
                action.form.requestSubmit();
            } else {
                HTMLFormElement.prototype.submit.call(action.form);
            }
        }

        return false;
    };

    window.afGetDataRows = function () {
        var tables = getMain().querySelectorAll("table");
        var rows = [];

        Array.prototype.forEach.call(tables, function (table) {
            Array.prototype.forEach.call(table.querySelectorAll("tr"), function (row) {
                var style = window.getComputedStyle(row);

                if (
                    row.hidden ||
                    row.style.display === "none" ||
                    style.display === "none" ||
                    style.visibility === "hidden"
                ) {
                    return;
                }

                var cells = Array.prototype.slice.call(
                    row.querySelectorAll("th, td")
                );

                var values = cells.map(function (cell) {
                    return cell.innerText.replace(/\s+/g, " ").trim();
                }).filter(function (value) {
                    return value && !/^(actions|view edit)$/i.test(value);
                });

                if (values.length > 1) rows.push(values);
            });
        });

        return rows.length > 1 ? rows : [];
    };

    function csvEscape(value) {
        var text = String(value == null ? "" : value);

        if (/^[\s\u0000-\u001F]*[=+@-]/.test(text)) {
            text = "'" + text;
        }

        return '"' + text.replace(/"/g, '""') + '"';
    }

    window.afExportExcel = function () {
        var menu = document.getElementById("afContextMenu");

        if (menu) menu.style.display = "none";

        var rows = window.afGetDataRows();

        if (!rows.length) {
            window.alert("There is no table data available to export on this page.");
            return;
        }

        var csv = "\uFEFF" + rows.map(function (row) {
            return row.map(csvEscape).join(",");
        }).join("\r\n");

        var blobUrl = URL.createObjectURL(
            new Blob([csv], { type: "text/csv;charset=utf-8;" })
        );

        var link = document.createElement("a");
        link.href = blobUrl;

        link.download =
            "ApexFleet_Export_" +
            new Date().toISOString().slice(0, 10) +
            ".csv";

        document.body.appendChild(link);
        link.click();
        link.remove();

        window.setTimeout(function () {
            URL.revokeObjectURL(blobUrl);
        }, 1000);
    };

    function injectStyles() {
        if (document.getElementById("apexfleet-shell-styles")) return;

        var style = document.createElement("style");
        style.id = "apexfleet-shell-styles";

        style.textContent = [
            ".af-field-invalid{border-color:#dc2626!important;outline:1px solid rgba(220,38,38,.18)!important}",
            ".af-inline-err{display:block;margin-top:4px;color:#b91c1c;font-size:12px;font-weight:600}",
            ".af-val-banner{margin:0 0 16px;padding:12px 16px;border:1px solid #fca5a5;border-radius:8px;background:#fef2f2;color:#991b1b}",
            ".af-val-banner p{margin:0 0 6px;font-weight:700}",
            ".af-val-banner ul{margin:0;padding-left:20px}",
            ".hdr-btn.is-disabled,[aria-disabled='true']{cursor:not-allowed;opacity:.45}"
        ].join("\n");

        document.head.appendChild(style);
    }

    function createContextMenu() {
        var menu = document.getElementById("afContextMenu");

        if (!menu) {
            menu = document.createElement("div");
            menu.id = "afContextMenu";
            menu.setAttribute("role", "menu");
        }

        function addMenuButton(label, callback) {
            var button = document.createElement("button");
            button.type = "button";
            button.textContent = label;

            button.style.cssText = [
                "display:block",
                "width:100%",
                "padding:9px 10px",
                "border:0",
                "border-radius:6px",
                "background:transparent",
                "color:#1e293b",
                "font-size:13px",
                "font-weight:600",
                "text-align:left",
                "cursor:pointer"
            ].join(";");

            button.addEventListener("click", callback);
            menu.appendChild(button);
        }

        menu.style.cssText = [
            "position:fixed",
            "display:none",
            "min-width:220px",
            "padding:6px",
            "background:#fff",
            "color:#0f172a",
            "border:1px solid #cbd5e1",
            "border-radius:8px",
            "box-shadow:0 12px 28px rgba(15,23,42,.24)",
            "z-index:99999"
        ].join(";");

        if (!menu.children.length) {
            addMenuButton("Export to Excel (CSV)", window.afExportExcel);

            addMenuButton("Print Page", function () {
                window.print();
            });
        }

        if (!menu.isConnected) {
            document.body.appendChild(menu);
        }

        return menu;
    }

    function snapshotForm(form) {
        return Array.prototype.map.call(form.elements, function (field) {
            if (!isControl(field)) return "";

            if (field.type === "checkbox" || field.type === "radio") {
                return field.name + "=" + (field.checked ? "1" : "0");
            }

            if (field.tagName === "SELECT" && field.multiple) {
                return field.name + "=" +
                    Array.prototype.map.call(
                        field.selectedOptions,
                        function (option) {
                            return option.value;
                        }
                    ).join("|");
            }

            return field.name + "=" + field.value;
        }).join("&");
    }

    function initialise() {
        injectStyles();

        var collapsed = false;

        try {
            collapsed = window.localStorage.getItem("af_nav_c") === "1";
        } catch (ignore) {
            collapsed = false;
        }

        setNavCollapsed(collapsed);

        var toggle = document.getElementById("sidebarToggle");

        if (toggle && !toggle.hasAttribute("onclick")) {
            toggle.addEventListener("click", window.afToggleNav);
        }

        var newButton = document.getElementById("hdrNewBtn");

        configureNavigationAction(
            newButton,
            getNewUrl(),
            window.afOpenNew
        );

        var uploadButton = document.getElementById("hdrUploadBtn");

        configureNavigationAction(
            uploadButton,
            getUploadUrl(),
            window.afOpenUpload
        );

        var saveButton = document.getElementById("hdrSaveBtn");
        var form = findForm();

        if (saveButton) {
            saveButton.disabled = true;
            saveButton.classList.add("is-disabled");
            saveButton.classList.remove("is-active");

            if (form) {
                var initialSnapshot = snapshotForm(form);

                var updateSaveState = function (event) {
                    if (event && isControl(event.target)) {
                        checkSingleField(event.target, true);
                    }

                    var hasErrors =
                        form.querySelectorAll(".af-field-invalid").length > 0;

                    var changed =
                        snapshotForm(form) !== initialSnapshot;

                    var enabled =
                        changed && !hasErrors && !isAllOrgs();

                    saveButton.disabled = !enabled;
                    saveButton.classList.toggle("is-active", enabled);
                    saveButton.classList.toggle("is-disabled", !enabled);
                };

                form.addEventListener("input", updateSaveState);
                form.addEventListener("change", updateSaveState);
                form.addEventListener("blur", updateSaveState, true);

                form.addEventListener("submit", function (event) {
                    if (!validateForm(form)) {
                        event.preventDefault();
                        event.stopPropagation();
                    }
                });

                if (!saveButton.hasAttribute("onclick")) {
                    saveButton.addEventListener("click", window.afSaveForm);
                }
            }
        }

        var deleteButton = document.getElementById("hdrDeleteBtn");
        var deleteAction = findDeleteAction();

        if (deleteButton) {
            var deleteEnabled = !!deleteAction && !isAllOrgs();

            deleteButton.classList.toggle("is-active", deleteEnabled);
            deleteButton.classList.toggle("is-disabled", !deleteEnabled);

            deleteButton.setAttribute(
                "aria-disabled",
                deleteEnabled ? "false" : "true"
            );

            if (deleteButton.tagName !== "A") {
                deleteButton.disabled = !deleteEnabled;
            }

            if (deleteButton.tagName === "A") {
                if (deleteEnabled && deleteAction.type === "link") {
                    deleteButton.setAttribute("href", deleteAction.href);
                } else {
                    deleteButton.removeAttribute("href");
                }
            }

            if (deleteEnabled && !deleteButton.hasAttribute("onclick")) {
                deleteButton.addEventListener("click", window.afDeleteRecord);
            }
        }

        var contextMenu = createContextMenu();

        document.addEventListener("contextmenu", function (event) {
            if (
                !contextMenu ||
                isControl(event.target) ||
                event.target.closest("input, textarea, select, button, a")
            ) {
                return;
            }

            if (window.afGetDataRows().length > 1) {
                event.preventDefault();

                contextMenu.style.display = "block";

                contextMenu.style.left =
                    Math.max(4, Math.min(event.clientX, window.innerWidth - 230)) +
                    "px";

                contextMenu.style.top =
                    Math.max(4, Math.min(event.clientY, window.innerHeight - 100)) +
                    "px";
            } else {
                contextMenu.style.display = "none";
            }
        });

        document.addEventListener("click", function (event) {
            if (contextMenu && !contextMenu.contains(event.target)) {
                contextMenu.style.display = "none";
            }
        });

        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape" && contextMenu) {
                contextMenu.style.display = "none";
            }
        });

        window.addEventListener("resize", function () {
            var isCollapsed =
                document.body.classList.contains("sidebar-collapsed");

            setNavCollapsed(isCollapsed);
        });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", initialise, { once: true });
    } else {
        initialise();
    }
})();
