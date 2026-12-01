/**
 * BirthdayWishModule.js
 * Plug-and-Play Modular Birthday Wish & List Management for Students & Staff
 * Backed by standalone BirthdayHandler.ashx
 */

(function () {
    // Determine dynamic handler URL based on path depth
    function getHandlerUrl() {
        const segments = window.location.pathname.replace(/^\/+/g, '').split('/');
        return segments.length > 1 ? '../BirthdayHandler.ashx' : 'BirthdayHandler.ashx';
    }

    // Inject Custom Styles for Birthday Modal
    function injectBirthdayStyles() {
        if (document.getElementById('bday-custom-styles')) return;
        const style = document.createElement('style');
        style.id = 'bday-custom-styles';
        style.innerHTML = `
            .bday-modal-backdrop {
                position: fixed;
                top: 0;
                left: 0;
                width: 100vw;
                height: 100vh;
                background: rgba(15, 23, 42, 0.65);
                backdrop-filter: blur(4px);
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 99999;
                animation: bdayFadeIn 0.25s ease-out;
            }
            .bday-modal-card {
                background: #ffffff;
                width: 95%;
                max-width: 650px;
                border-radius: 16px;
                box-shadow: 0 20px 40px -15px rgba(0,0,0,0.3);
                overflow: hidden;
                display: flex;
                flex-direction: column;
                max-height: 90vh;
                animation: bdayScaleUp 0.3s cubic-bezier(0.16, 1, 0.3, 1);
                border: 1px solid #e2e8f0;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            }
            .bday-modal-header {
                background: linear-gradient(135deg, #4f46e5, #7c3aed);
                padding: 16px 20px;
                color: #ffffff;
                display: flex;
                align-items: center;
                justify-content: space-between;
            }
            .bday-modal-header h3 {
                margin: 0;
                font-size: 18px;
                font-weight: 700;
                display: flex;
                align-items: center;
                gap: 8px;
                color: #ffffff;
            }
            .bday-modal-header .bday-count-badge {
                background: rgba(255, 255, 255, 0.25);
                padding: 3px 10px;
                border-radius: 20px;
                font-size: 13px;
                font-weight: 600;
            }
            .bday-close-x {
                background: transparent;
                border: none;
                color: #ffffff;
                font-size: 20px;
                cursor: pointer;
                opacity: 0.8;
                transition: opacity 0.2s;
                line-height: 1;
                padding: 4px;
            }
            .bday-close-x:hover {
                opacity: 1;
                transform: scale(1.1);
            }
            .bday-modal-body {
                padding: 20px;
                overflow-y: auto;
                flex: 1;
                color: #1e293b;
            }
            .bday-section-title {
                font-size: 13px;
                font-weight: 700;
                text-transform: uppercase;
                color: #64748b;
                margin-bottom: 8px;
                letter-spacing: 0.5px;
            }
            .bday-table-container {
                max-height: 180px;
                overflow-y: auto;
                border: 1px solid #e2e8f0;
                border-radius: 10px;
                margin-bottom: 16px;
                background: #f8fafc;
            }
            .bday-table {
                width: 100%;
                border-collapse: collapse;
                text-align: left;
                font-size: 13px;
            }
            .bday-table th {
                background: #f1f5f9;
                color: #334155;
                font-weight: 600;
                padding: 10px 12px;
                position: sticky;
                top: 0;
                border-bottom: 2px solid #e2e8f0;
                z-index: 2;
            }
            .bday-table td {
                padding: 9px 12px;
                border-bottom: 1px solid #e2e8f0;
                color: #0f172a;
            }
            .bday-table tr:hover {
                background: #f1f5f9;
            }
            .bday-table .bday-tag {
                background: #dbeafe;
                color: #1e40af;
                font-weight: 600;
                padding: 2px 8px;
                border-radius: 6px;
                font-size: 12px;
                display: inline-block;
            }
            .bday-textarea-label {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 6px;
                font-size: 13px;
                font-weight: 600;
                color: #334155;
            }
            .bday-textarea {
                width: 100%;
                box-sizing: border-box;
                border: 1.5px solid #cbd5e1;
                border-radius: 10px;
                padding: 10px 12px;
                font-size: 13.5px;
                line-height: 1.5;
                font-family: inherit;
                resize: vertical;
                min-height: 80px;
                max-height: 140px;
                transition: border-color 0.2s, box-shadow 0.2s;
                background: #ffffff;
                color: #1e293b;
            }
            .bday-textarea:focus {
                outline: none;
                border-color: #6366f1;
                box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15);
            }
            .bday-tag-hint {
                font-size: 11.5px;
                color: #64748b;
                margin-top: 5px;
                display: flex;
                align-items: center;
                gap: 4px;
            }
            .bday-tag-hint code {
                background: #ede9fe;
                color: #6d28d9;
                padding: 2px 6px;
                border-radius: 4px;
                font-weight: 600;
            }
            .bday-modal-footer {
                padding: 14px 20px;
                background: #f8fafc;
                border-top: 1px solid #e2e8f0;
                display: flex;
                justify-content: flex-end;
                gap: 10px;
                align-items: center;
            }
            .bday-btn {
                padding: 9px 18px;
                border-radius: 8px;
                font-size: 13.5px;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.2s ease;
                border: none;
                display: inline-flex;
                align-items: center;
                gap: 6px;
            }
            .bday-btn-secondary {
                background: #e2e8f0;
                color: #475569;
            }
            .bday-btn-secondary:hover {
                background: #cbd5e1;
                color: #1e293b;
            }
            .bday-btn-primary {
                background: linear-gradient(135deg, #10b981, #059669);
                color: #ffffff;
                box-shadow: 0 2px 6px rgba(16, 185, 129, 0.3);
            }
            .bday-btn-primary:hover {
                background: linear-gradient(135deg, #059669, #047857);
                box-shadow: 0 4px 10px rgba(16, 185, 129, 0.4);
                transform: translateY(-1px);
            }
            .bday-btn-primary:disabled {
                opacity: 0.6;
                cursor: not-allowed;
                transform: none;
            }
            @keyframes bdayFadeIn {
                from { opacity: 0; }
                to { opacity: 1; }
            }
            @keyframes bdayScaleUp {
                from { opacity: 0; transform: scale(0.95); }
                to { opacity: 1; transform: scale(1); }
            }
        `;
        document.head.appendChild(style);
    }

    // Default Birthday Wish Templates
    const DEFAULT_STUDENT_WISH = "Happy Birthday, dear {StudentName}! Thinking of our time together, my heart fills with pride for the wonderful person you are. You have been a bright light in class, eager to learn and grow through every lesson. On your special day, I wish you deep peace, strong health, and a heart full of confidence. May every goal you set come true, every opportunity open wide, and every moment remind you how valued you are. Thank you for being such a dedicated student—here is to a birthday as bright as your future!";
    const DEFAULT_STAFF_WISH = "Dear {StaffName}, Wishing you a very Happy Birthday! Thank you for your dedication, hard work, and valuable contribution. Wishing you success and good health.";

    // Open Student Birthday Modal
    window.openStudentBirthdayModal = function () {
        injectBirthdayStyles();

        if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').show();

        $.ajax({
            type: "GET",
            url: getHandlerUrl() + "?action=getStudentList",
            dataType: "json",
            success: function (data) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                const students = Array.isArray(data) ? data : (data.d || []);
                renderStudentModal(students);
            },
            error: function (xhr) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                console.error("Error fetching birthday students:", xhr);
                alert("Unable to fetch today's birthday student list.");
            }
        });
    };

    // Open Staff Birthday Modal
    window.openStaffBirthdayModal = function () {
        injectBirthdayStyles();

        if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').show();

        $.ajax({
            type: "GET",
            url: getHandlerUrl() + "?action=getStaffList",
            dataType: "json",
            success: function (data) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                const staffList = Array.isArray(data) ? data : (data.d || []);
                renderStaffModal(staffList);
            },
            error: function (xhr) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                console.error("Error fetching birthday staff:", xhr);
                alert("Unable to fetch today's birthday staff list.");
            }
        });
    };

    // Close Modal
    window.closeBirthdayModal = function () {
        const modal = document.getElementById('bdayModalBackdrop');
        if (modal) modal.remove();
    };

    // Render Student Modal HTML
    function renderStudentModal(students) {
        closeBirthdayModal();

        let tableRows = '';
        if (students.length === 0) {
            tableRows = `<tr><td colspan="4" style="text-align:center; padding:15px; color:#64748b;">No student birthdays today.</td></tr>`;
        } else {
            students.forEach((stu, index) => {
                tableRows += `
                    <tr>
                        <td style="text-align:center; width:45px; font-weight:600;">${index + 1}</td>
                        <td style="font-weight:600; color:#1e293b;">${stu.Name || '-'}</td>
                        <td><span class="bday-tag">${stu.Standard || '-'}</span></td>
                        <td><span class="bday-tag" style="background:#fef3c7; color:#92400e;">${stu.Division || '-'}</span></td>
                    </tr>
                `;
            });
        }

        const modalHtml = `
            <div id="bdayModalBackdrop" class="bday-modal-backdrop" onclick="if(event.target === this) closeBirthdayModal();">
                <div class="bday-modal-card" onclick="event.stopPropagation();">
                    <div class="bday-modal-header">
                        <h3>🎂 Today's Birthday Students <span class="bday-count-badge">${students.length}</span></h3>
                        <button type="button" class="bday-close-x" onclick="closeBirthdayModal();" title="Close">&times;</button>
                    </div>
                    <div class="bday-modal-body">
                        <div class="bday-section-title">Students List</div>
                        <div class="bday-table-container">
                            <table class="bday-table">
                                <thead>
                                    <tr>
                                        <th style="width:45px; text-align:center;">#</th>
                                        <th>Student Name</th>
                                        <th>Standard</th>
                                        <th>Division</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    ${tableRows}
                                </tbody>
                            </table>
                        </div>

                        <div class="bday-textarea-label">
                            <span>✏️ Birthday Wish Message (Editable)</span>
                        </div>
                        <textarea id="txtBdayCustomWish" class="bday-textarea" rows="3">${DEFAULT_STUDENT_WISH}</textarea>
                        <div class="bday-tag-hint">
                            <span>💡 <code>{StudentName}</code> will automatically be replaced with the actual student name.</span>
                        </div>
                    </div>
                    <div class="bday-modal-footer">
                        <button type="button" class="bday-btn bday-btn-secondary" onclick="closeBirthdayModal();">Cancel</button>
                        <button type="button" id="btnSendBdayWish" class="bday-btn bday-btn-primary" onclick="submitStudentBirthdayWish();" ${students.length === 0 ? 'disabled' : ''}>
                            🚀 Send Birthday Wish
                        </button>
                    </div>
                </div>
            </div>
        `;

        document.body.insertAdjacentHTML('beforeend', modalHtml);
    }

    // Render Staff Modal HTML
    function renderStaffModal(staffList) {
        closeBirthdayModal();

        let tableRows = '';
        if (staffList.length === 0) {
            tableRows = `<tr><td colspan="4" style="text-align:center; padding:15px; color:#64748b;">No staff birthdays today.</td></tr>`;
        } else {
            staffList.forEach((staff, index) => {
                tableRows += `
                    <tr>
                        <td style="text-align:center; width:45px; font-weight:600;">${index + 1}</td>
                        <td style="font-weight:600; color:#1e293b;">${staff.Name || '-'}</td>
                        <td><span class="bday-tag">${staff.Department || '-'}</span></td>
                        <td><span class="bday-tag" style="background:#e0e7ff; color:#3730a3;">${staff.Designation || '-'}</span></td>
                    </tr>
                `;
            });
        }

        const modalHtml = `
            <div id="bdayModalBackdrop" class="bday-modal-backdrop" onclick="if(event.target === this) closeBirthdayModal();">
                <div class="bday-modal-card" onclick="event.stopPropagation();">
                    <div class="bday-modal-header" style="background: linear-gradient(135deg, #0284c7, #2563eb);">
                        <h3>🎉 Today's Birthday Staff <span class="bday-count-badge">${staffList.length}</span></h3>
                        <button type="button" class="bday-close-x" onclick="closeBirthdayModal();" title="Close">&times;</button>
                    </div>
                    <div class="bday-modal-body">
                        <div class="bday-section-title">Staff Members</div>
                        <div class="bday-table-container">
                            <table class="bday-table">
                                <thead>
                                    <tr>
                                        <th style="width:45px; text-align:center;">#</th>
                                        <th>Staff Name</th>
                                        <th>Department</th>
                                        <th>Designation</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    ${tableRows}
                                </tbody>
                            </table>
                        </div>

                        <div class="bday-textarea-label">
                            <span>✏️ Birthday Wish Message (Editable)</span>
                        </div>
                        <textarea id="txtBdayCustomWishStaff" class="bday-textarea" rows="3">${DEFAULT_STAFF_WISH}</textarea>
                        <div class="bday-tag-hint">
                            <span>💡 <code>{StaffName}</code> will automatically be replaced with the actual staff name.</span>
                        </div>
                    </div>
                    <div class="bday-modal-footer">
                        <button type="button" class="bday-btn bday-btn-secondary" onclick="closeBirthdayModal();">Cancel</button>
                        <button type="button" id="btnSendStaffBdayWish" class="bday-btn bday-btn-primary" style="background: linear-gradient(135deg, #2563eb, #1d4ed8);" onclick="submitStaffBirthdayWish();" ${staffList.length === 0 ? 'disabled' : ''}>
                            🚀 Send Birthday Wish
                        </button>
                    </div>
                </div>
            </div>
        `;

        document.body.insertAdjacentHTML('beforeend', modalHtml);
    }

    // Submit Student Wish
    window.submitStudentBirthdayWish = function () {
        const wishText = document.getElementById('txtBdayCustomWish').value.trim();
        if (!wishText) {
            alert('Please enter a birthday wish message.');
            return;
        }

        const sendBtn = document.getElementById('btnSendBdayWish');
        if (sendBtn) {
            sendBtn.disabled = true;
            sendBtn.innerHTML = '⏳ Sending...';
        }

        if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').show();

        $.ajax({
            type: "POST",
            url: getHandlerUrl() + "?action=sendStudentWish",
            data: { Wish: wishText },
            dataType: "json",
            success: function (res) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                closeBirthdayModal();
                if (res.code >= 1 || res.count >= 1 || res.success) {
                    if (typeof jAlert === 'function') {
                        jAlert('Birthday wishes sent successfully to today\'s birthday students!', '🎉 Birthday Message Sent', function () { });
                    } else {
                        alert('Birthday wishes sent successfully to today\'s birthday students!');
                    }
                } else if (res.count === 0 || res.code === 0) {
                    if (typeof jAlert === 'function') {
                        jAlert('No students found for birthday wish today.', 'Alert', function () { });
                    } else {
                        alert('No students found for birthday wish today.');
                    }
                } else {
                    if (typeof jAlert === 'function') {
                        jAlert('Technical issue while sending birthday wish. Please contact admin.', 'Error', function () { });
                    } else {
                        alert('Technical issue while sending birthday wish. Please contact admin.');
                    }
                }
            },
            error: function (xhr) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                if (sendBtn) {
                    sendBtn.disabled = false;
                    sendBtn.innerHTML = '🚀 Send Birthday Wish';
                }
                console.error('Error sending student wish:', xhr);
                if (typeof jAlert === 'function') {
                    jAlert('Network error while sending birthday wish.', 'Error', function () { });
                } else {
                    alert('Network error while sending birthday wish.');
                }
            }
        });
    };

    // Submit Staff Wish
    window.submitStaffBirthdayWish = function () {
        const wishText = document.getElementById('txtBdayCustomWishStaff').value.trim();
        if (!wishText) {
            alert('Please enter a birthday wish message.');
            return;
        }

        const sendBtn = document.getElementById('btnSendStaffBdayWish');
        if (sendBtn) {
            sendBtn.disabled = true;
            sendBtn.innerHTML = '⏳ Sending...';
        }

        if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').show();

        $.ajax({
            type: "POST",
            url: getHandlerUrl() + "?action=sendStaffWish",
            data: { Wish: wishText },
            dataType: "json",
            success: function (res) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                closeBirthdayModal();
                if (res.code >= 1 || res.count >= 1 || res.success) {
                    if (typeof jAlert === 'function') {
                        jAlert('Birthday wish sent successfully to the staff!', '🎉 Birthday Message Sent', function () { });
                    } else {
                        alert('Birthday wish sent successfully to the staff!');
                    }
                } else if (res.count === 0 || res.code === 0) {
                    if (typeof jAlert === 'function') {
                        jAlert('No staff found for birthday wish today.', 'Alert', function () { });
                    } else {
                        alert('No staff found for birthday wish today.');
                    }
                } else {
                    if (typeof jAlert === 'function') {
                        jAlert('Technical issue while sending birthday wish. Please contact admin.', 'Error', function () { });
                    } else {
                        alert('Technical issue while sending birthday wish. Please contact admin.');
                    }
                }
            },
            error: function (xhr) {
                if (typeof $('#wait') !== 'undefined' && $('#wait').length) $('#wait').hide();
                if (sendBtn) {
                    sendBtn.disabled = false;
                    sendBtn.innerHTML = '🚀 Send Birthday Wish';
                }
                console.error('Error sending staff wish:', xhr);
                if (typeof jAlert === 'function') {
                    jAlert('Network error while sending birthday wish.', 'Error', function () { });
                } else {
                    alert('Network error while sending birthday wish.');
                }
            }
        });
    };

    // Attach click listeners to Dashboard elements
    window.attachBirthdayModuleHandlers = function () {
        const studentEl = document.getElementById('studentBirthdayCount');
        if (studentEl) {
            studentEl.style.cursor = 'pointer';
            studentEl.title = 'Click to view birthday students and send wish';
            studentEl.onclick = function () {
                openStudentBirthdayModal();
            };
        }

        const staffEl = document.getElementById('staffBirthdayCount');
        if (staffEl) {
            staffEl.style.cursor = 'pointer';
            staffEl.title = 'Click to view birthday staff and send wish';
            staffEl.onclick = function () {
                openStaffBirthdayModal();
            };
        }
    };

    // Auto-initialize on DOM Ready / Sys Load
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', window.attachBirthdayModuleHandlers);
    } else {
        window.attachBirthdayModuleHandlers();
    }

    if (typeof Sys !== 'undefined' && Sys.Application) {
        Sys.Application.add_load(window.attachBirthdayModuleHandlers);
    }
})();
