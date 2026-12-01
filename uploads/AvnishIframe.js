var newTitle = "";

function injectStylesAndModal() {
    if (!document.getElementById("modalStyle")) {
        const css = `
        <style id="modalStyle">
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');
            
            .modal {
                display: none;
                position: fixed;
                z-index: 99999;
                left: 0;
                top: 0;
                width: 100%;
                height: 100%;
                overflow: hidden;
                background: rgba(15, 23, 42, 0.6);
                backdrop-filter: blur(8px);
                -webkit-backdrop-filter: blur(8px);
                opacity: 0;
                transition: opacity 0.25s ease-out;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            }

            .modal.show {
                display: block;
                opacity: 1;
            }

            .modal-content {
                background: #ffffff;
                margin: 2% auto;
                width: 92%;
                max-width: 1200px;
                height: 90vh;
                border-radius: 16px;
                overflow: hidden;
                box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25), 0 0 0 1px rgba(0, 0, 0, 0.05);
                display: flex;
                flex-direction: column;
                transform: scale(0.97) translateY(10px);
                transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
            }

            .modal.show .modal-content {
                transform: scale(1) translateY(0);
            }

            .modal-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 14px 24px;
                border-bottom: 1px solid #f1f5f9;
                background: #ffffff;
                flex-shrink: 0;
            }

            .modal-header-left {
                display: flex;
                align-items: center;
                gap: 12px;
            }

            .modal-icon-container {
                display: flex;
                align-items: center;
                justify-content: center;
                width: 40px;
                height: 40px;
                border-radius: 10px;
                background: #eff6ff;
                color: #2563eb;
            }

            .modal-title-group {
                display: flex;
                flex-direction: column;
            }

            .modal-title {
                margin: 0;
                font-size: 16px;
                font-weight: 600;
                color: #0f172a;
                line-height: 1.25;
            }

            .modal-subtitle {
                margin: 2px 0 0 0;
                font-size: 12px;
                color: #64748b;
            }

            .modal-header-right {
                display: flex;
                align-items: center;
                gap: 16px;
            }

            .control-group {
                display: flex;
                flex-direction: column;
                gap: 4px;
            }

            .control-label {
                font-size: 10px;
                font-weight: 600;
                color: #64748b;
                text-transform: uppercase;
                letter-spacing: 0.05em;
            }

            .control-select {
                padding: 6px 12px;
                font-size: 13px;
                border-radius: 8px;
                border: 1px solid #e2e8f0;
                background-color: #f8fafc;
                color: #334155;
                outline: none;
                cursor: pointer;
                font-weight: 500;
                transition: all 0.2s ease;
            }

            .control-select:hover {
                border-color: #cbd5e1;
                background-color: #f1f5f9;
            }

            .control-select:focus {
                border-color: #3b82f6;
                box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.15);
            }

            .print-btn {
                display: inline-flex;
                align-items: center;
                gap: 8px;
                padding: 8px 18px;
                border: none;
                border-radius: 8px;
                background: #2563eb;
                color: #ffffff;
                font-size: 14px;
                font-weight: 500;
                cursor: pointer;
                transition: all 0.2s ease;
                box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2), 0 2px 4px -2px rgba(37, 99, 235, 0.2);
            }

            .print-btn:hover {
                background: #1d4ed8;
                transform: translateY(-1px);
                box-shadow: 0 6px 8px -1px rgba(37, 99, 235, 0.25), 0 4px 6px -2px rgba(37, 99, 235, 0.25);
            }

            .print-btn:active {
                background: #1e40af;
                transform: translateY(0);
            }

            .btn-icon {
                flex-shrink: 0;
            }

            .close-btn {
                display: flex;
                align-items: center;
                justify-content: center;
                width: 36px;
                height: 36px;
                border: none;
                border-radius: 50%;
                color: #64748b;
                background: #f1f5f9;
                cursor: pointer;
                transition: all 0.2s ease;
                padding: 0;
            }

            .close-btn:hover {
                background: #fee2e2;
                color: #ef4444;
                transform: rotate(90deg);
            }

            .iframe-wrap {
                flex-grow: 1;
                background: #f8fafc;
                padding: 24px;
                display: flex;
                justify-content: center;
                overflow-y: auto;
            }

            #docPreview {
                width: 100%;
                max-width: 580px; /* Default A5 size max width */
                height: 100%;
                min-height: 500px;
                border: none;
                background: #ffffff;
                border-radius: 8px;
                box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -4px rgba(0, 0, 0, 0.08);
                transition: max-width 0.3s ease;
            }

            @media (max-width: 768px) {
                .modal-content {
                    width: 96%;
                    height: 95vh;
                    margin: 2% auto;
                }
                
                .modal-header {
                    flex-direction: column;
                    align-items: stretch;
                    gap: 16px;
                    padding: 16px;
                }
                
                .modal-header-right {
                    flex-wrap: wrap;
                    gap: 12px;
                }
                
                .control-group {
                    flex-grow: 1;
                }
                
                .control-select {
                    width: 100%;
                }
                
                .print-btn {
                    width: 100%;
                    justify-content: center;
                    order: 1;
                }
                
                .close-btn {
                    position: absolute;
                    top: 12px;
                    right: 12px;
                }
                
                .iframe-wrap {
                    padding: 12px;
                }
            }
        </style>
        `;
        document.head.insertAdjacentHTML("beforeend", css);
    }

    if (!document.getElementById("myModal")) {
        const Aiframe = `
        <div id="myModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-header-left">
                        <div class="modal-icon-container">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
                        </div>
                        <div class="modal-title-group">
                            <h3 id="modalTitle" class="modal-title">Document Preview</h3>
                        </div>
                    </div>
                    
                    <div class="modal-header-right">
                        <div class="control-group">
                            <label for="paperSizeSelect" class="control-label">Paper Size</label>
                            <select id="paperSizeSelect" onchange="applyPrintStyles()" class="control-select">
                                <option value="A4">A4 (Standard)</option>
                                <option value="A5" selected>A5 (Small)</option>
                            </select>
                        </div>
                        
                        <div class="control-group">
                            <label for="printScaleSelect" class="control-label">Scale</label>
                            <select id="printScaleSelect" onchange="applyPrintStyles()" class="control-select">
                                <option value="100%">100%</option>
                                <option value="90%">90%</option>
                                <option value="85%">85%</option>
                                <option value="80%">80%</option>
                                <option value="75%">75%</option>
                                <option value="70%">70%</option>
                                <option value="65%">65%</option>
                                <option value="60%" selected>60% (Fit A5)</option>
                                <option value="55%">55%</option>
                                <option value="50%">50%</option>
                            </select>
                        </div>
                        
                        <button type="button" class="print-btn" onclick="printFrame()">
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="btn-icon"><polyline points="6 9 6 2 18 2 18 9"></polyline><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><rect x="6" y="14" width="12" height="8"></rect></svg>
                            Print
                        </button>
                        
                        <button type="button" class="close-btn" onclick="closeModal()" aria-label="Close">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
                        </button>
                    </div>
                </div>

                <div class="iframe-wrap">
                    <iframe id="docPreview"></iframe>
                </div>
            </div>
        </div>`;
        document.body.insertAdjacentHTML("beforeend", Aiframe);
        
        // Add backdrop click listener for closing the modal
        document.getElementById("myModal").addEventListener("click", function(event) {
            if (event.target === this) {
                closeModal();
            }
        });
    }
}

function applyPrintStyles() {
    var sizeSelect = document.getElementById("paperSizeSelect");
    var scaleSelect = document.getElementById("printScaleSelect");
    if (!sizeSelect || !scaleSelect) return;
    
    var size = sizeSelect.value;
    
    // Auto-update scale dropdown when paper size is switched
    var prevSize = sizeSelect.getAttribute("data-prev-size") || "";
    if (prevSize !== size) {
        if (size === "A5") {
            scaleSelect.value = "90%";
        } else {
            scaleSelect.value = "100%";
        }
        sizeSelect.setAttribute("data-prev-size", size);
    }
    
    var scale = scaleSelect.value;
    
    var scalePercent = parseInt(scale);
    var scaleValue = scalePercent / 100;
    var widthValue = (100 / scaleValue).toFixed(2);
    
    var iframe = document.getElementById("docPreview");
    if (iframe && iframe.contentWindow) {
        var doc = iframe.contentWindow.document;
        var styleEl = doc.getElementById("print-page-style");
        if (!styleEl) {
            styleEl = doc.createElement("style");
            styleEl.id = "print-page-style";
            
            // Append to head, body, or documentElement to be safe
            var target = doc.head || doc.body || doc.documentElement;
            target.appendChild(styleEl);
        }
        
        if (size === "A5") {
            iframe.style.maxWidth = "580px"; // Visual simulator for A5
        } else {
            iframe.style.maxWidth = "840px"; // Visual simulator for A4
        }
        
        var css = `
            /* Ensure document fits screen width without scrollbars when scaled */
            html {
                overflow-x: hidden !important;
                width: 100% !important;
            }
            
            /* Apply border-box sizing globally inside iframe content */
            *, *:before, *:after {
                box-sizing: border-box !important;
            }
            
            /* Screen Scaling - Scales from top-left, expanding content width to prevent offset/margins bug */
            body {
                transform: scale(${scaleValue}) !important;
                transform-origin: top left !important;
                width: ${widthValue}% !important;
                max-width: ${widthValue}% !important;
                -webkit-print-color-adjust: exact !important;
                print-color-adjust: exact !important;
                margin: 0 !important;
                padding-right: 25px !important; /* Safety padding to prevent name cut-off */
                box-sizing: border-box !important;
            }
            
            /* Print Scaling & Page Setup */
            @media print {
                @page {
                    margin: ${size === 'A5' ? '5mm' : '10mm'};
                }
                html {
                    width: 100% !important;
                    overflow: visible !important;
                }
                body {
                    transform: scale(${scaleValue}) !important;
                    transform-origin: top left !important;
                    width: ${widthValue}% !important;
                    max-width: ${widthValue}% !important;
                    -webkit-print-color-adjust: exact !important;
                    print-color-adjust: exact !important;
                    margin: 0 !important;
                    padding-right: 25px !important; /* Safety padding to prevent name cut-off */
                    overflow: visible !important;
                    background: #fff !important;
                }
                
                /* Hide buttons or inputs inside the printed content */
                .no-print, .non-printable, button, input[type="button"], input[type="submit"] {
                    display: none !important;
                }
                
                /* Avoid split rows or images across page boundaries */
                tr, img {
                    page-break-inside: avoid !important;
                    break-inside: avoid !important;
                }
            }
        `;
        styleEl.innerHTML = css;
    }
}

function openModal(htmlContent, Title) {
    // debugger;
    newTitle = Title;
    injectStylesAndModal();

    var iframe = document.getElementById("docPreview");
    var doc = iframe.contentWindow.document;
   
    doc.open();
    doc.write(htmlContent);
    doc.close();
    
    // Set title in the modal header
    document.getElementById("modalTitle").innerText = Title || "Document Preview";
    
    // Set initial display styles in the iframe
    applyPrintStyles();
    
    // Show the modal with transition
    var modal = document.getElementById("myModal");
    modal.style.display = "block";
    modal.offsetHeight; // trigger reflow
    modal.classList.add("show");
}

function closeModal() {
    var modal = document.getElementById("myModal");
    if (modal) {
        modal.classList.remove("show");
        setTimeout(function () {
            modal.style.display = "none";
        }, 250);
    }
}

function printFrame() {
    var iframe = document.getElementById('docPreview');
    try {
        var currentTitle = document.title;
        document.title = newTitle;
        iframe.contentWindow.document.title = newTitle;

        // Call print styles check just before printing to guarantee update
        applyPrintStyles();

        setTimeout(function () {
            iframe.contentWindow.focus();
            iframe.contentWindow.print();

            setTimeout(function () {
                document.title = currentTitle;
            }, 1000);
        }, 300);

    } catch (e) {
        console.log("Cannot access iframe document (cross-origin issue)", e);
    }
}

function openModalfee(htmlContent, Title) {
    openModal(htmlContent, Title);
}