document.querySelectorAll('.folder-btn').forEach(button => {
    button.addEventListener('click', () => {
        const nestedList = button.nextElementSibling;
        nestedList.style.display = nestedList.style.display === 'block' ? 'none' : 'block';
        button.classList.toggle('expanded');
    });
});