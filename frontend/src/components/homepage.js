function setupFolderToggle() {
    const buttons = document.querySelectorAll('.folder-btn');
    buttons.forEach(button => {
        button.addEventListener('click', () => {
            const nestedList = button.nextElementSibling;
            if (nestedList) {
                nestedList.style.display = nestedList.style.display === 'block' ? 'none' : 'block';
                button.classList.toggle('expanded');
            }
        });
    });
}

module.exports = { setupFolderToggle };