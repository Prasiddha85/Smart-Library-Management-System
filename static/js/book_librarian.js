
document.addEventListener("DOMContentLoaded", function () {
    const searchInput = document.getElementById("bookSearch");
    const tableBody = document.getElementById("bookTableBody");
    const bookCount = document.getElementById("bookCount");
    const noResults = document.getElementById("noResults");

    if (!searchInput || !tableBody || !bookCount || !noResults) {
        return;
    }

    const rows = Array.from(tableBody.querySelectorAll("tr"));
    const bookRows = rows.filter(row => row.cells.length > 1);

    function filterBooks() {
        const searchText = searchInput.value.toLowerCase().trim();
        let visibleCount = 0;

        bookRows.forEach(function (row) {
            const matches = row.textContent
                .toLowerCase()
                .includes(searchText);

            row.hidden = !matches;

            if (matches) {
                visibleCount++;
            }
        });

        bookCount.textContent =
            visibleCount + (visibleCount === 1 ? " book" : " books");

        noResults.hidden = visibleCount !== 0 || bookRows.length === 0;
    }

    searchInput.addEventListener("input", filterBooks);
});
