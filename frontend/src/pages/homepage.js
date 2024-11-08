function setupFolderToggle() {
    const folderButtons = document.querySelectorAll('.folder-btn');

    folderButtons.forEach(button => {
        button.addEventListener('click', () => {
            const nestedList = button.nextElementSibling;
            const arrow = button.querySelector('.arrow');
            if (nestedList && nestedList.style.display === 'none') {
                nestedList.style.display = 'block';
                arrow.textContent = '▼';
            } else if (nestedList) {
                nestedList.style.display = 'none';
                arrow.textContent = '▶';
            }
        });
    });
}

document.addEventListener('DOMContentLoaded', setupFolderToggle);

export { setupFolderToggle };