let currentPageIndex = 0;

function displayPage(pageIndex) {
    currentPageIndex = pageIndex;  
    document.getElementById('page-title').textContent = pages[pageIndex].title;
    document.getElementById('page-text').textContent = pages[pageIndex].content;
}

function nextPage() {
    if (currentPageIndex < pages.length - 1) {
        displayPage(currentPageIndex + 1);
    }
}

function previousPage() {
    if (currentPageIndex > 0) {
        displayPage(currentPageIndex - 1);
    }
}


displayPage(0);