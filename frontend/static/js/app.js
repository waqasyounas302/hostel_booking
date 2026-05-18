// =====================================
// Smart Hotel Booking System
// Frontend JavaScript
// =====================================

console.log("🏨 Hotel Booking System Loaded Successfully");

// Wait until page loads
document.addEventListener("DOMContentLoaded", function () {

    console.log("✅ DOM fully loaded");

    // Highlight table rows on click (optional UI enhancement)
    const rows = document.querySelectorAll("table tbody tr");

    rows.forEach(row => {
        row.addEventListener("click", function () {
            rows.forEach(r => r.classList.remove("table-active"));
            this.classList.add("table-active");
        });
    });

});