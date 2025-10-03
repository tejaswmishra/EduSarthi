// Custom JavaScript for Timetable Scheduler

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Confirm delete actions
    var deleteButtons = document.querySelectorAll('[data-confirm-delete]');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item?')) {
                e.preventDefault();
            }
        });
    });

    // Timetable generation progress
    var generateButton = document.getElementById('generate-timetable-btn');
    if (generateButton) {
        generateButton.addEventListener('click', function() {
            this.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status"></span>Generating...';
            this.disabled = true;
            this.classList.add('generating');
        });
    }

    // Form validation
    var forms = document.querySelectorAll('.needs-validation');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    // Search functionality
    var searchInputs = document.querySelectorAll('.search-input');
    searchInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            var searchTerm = this.value.toLowerCase();
            var table = this.closest('.table-responsive').querySelector('table');
            var rows = table.querySelectorAll('tbody tr');
            
            rows.forEach(function(row) {
                var text = row.textContent.toLowerCase();
                if (text.includes(searchTerm)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    });

    // Timetable entry hover effects
    var timetableEntries = document.querySelectorAll('.timetable-entry');
    timetableEntries.forEach(function(entry) {
        entry.addEventListener('mouseenter', function() {
            this.style.zIndex = '10';
            this.style.position = 'relative';
        });
        
        entry.addEventListener('mouseleave', function() {
            this.style.zIndex = '1';
        });
    });

    // Responsive table handling
    var tables = document.querySelectorAll('.table-responsive');
    tables.forEach(function(table) {
        if (table.scrollWidth > table.clientWidth) {
            table.style.border = '1px solid #dee2e6';
        }
    });

    // Auto-refresh for timetable generation status
    var statusElement = document.getElementById('generation-status');
    if (statusElement && statusElement.textContent.includes('Generating')) {
        setTimeout(function() {
            location.reload();
        }, 10000); // Refresh every 10 seconds during generation
    }
});

// Utility functions
function showAlert(message, type = 'info') {
    var alertContainer = document.getElementById('alert-container') || document.querySelector('main .container-fluid');
    var alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    alertContainer.insertBefore(alertDiv, alertContainer.firstChild);
    
    // Auto-hide after 5 seconds
    setTimeout(function() {
        var bsAlert = new bootstrap.Alert(alertDiv);
        bsAlert.close();
    }, 5000);
}

function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

function toggleLoading(element, isLoading) {
    if (isLoading) {
        element.disabled = true;
        element.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status"></span>Loading...';
    } else {
        element.disabled = false;
        element.innerHTML = element.getAttribute('data-original-text') || 'Submit';
    }
}

// Timetable specific functions
function exportTimetable(format = 'pdf') {
    // This would integrate with a PDF generation library
    showAlert('Export functionality will be implemented with a PDF generation library.', 'info');
}

function printTimetable() {
    window.print();
}

function setActiveTimetable(timetableId) {
    if (confirm('Set this timetable as active?')) {
        fetch(`/timetables/${timetableId}/set-active/`, {
            method: 'POST',
            headers: {
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
                'Content-Type': 'application/json',
            },
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showAlert('Timetable set as active successfully!', 'success');
                location.reload();
            } else {
                showAlert('Failed to set timetable as active.', 'danger');
            }
        })
        .catch(error => {
            showAlert('An error occurred while setting the timetable as active.', 'danger');
        });
    }
}

// Form enhancement functions
function enhanceForm(form) {
    // Add loading state to submit buttons
    var submitButtons = form.querySelectorAll('button[type="submit"], input[type="submit"]');
    submitButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            toggleLoading(this, true);
        });
    });

    // Add character counters for text areas
    var textareas = form.querySelectorAll('textarea[maxlength]');
    textareas.forEach(function(textarea) {
        var maxLength = textarea.getAttribute('maxlength');
        var counter = document.createElement('small');
        counter.className = 'form-text text-muted';
        counter.textContent = `0/${maxLength} characters`;
        
        textarea.parentNode.appendChild(counter);
        
        textarea.addEventListener('input', function() {
            counter.textContent = `${this.value.length}/${maxLength} characters`;
        });
    });
}

// Initialize form enhancements
document.addEventListener('DOMContentLoaded', function() {
    var forms = document.querySelectorAll('form');
    forms.forEach(enhanceForm);
});
