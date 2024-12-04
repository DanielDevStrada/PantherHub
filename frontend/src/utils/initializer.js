// FrontEnd/src/utils/initializer.js
import Modal from '../components/modal.js';

let modalInstance;

export function initializeModal() {
    if (!modalInstance) {
        modalInstance = new Modal('createModal', '.create-btn', '.close');
    }
}

// helper for testing:
export function resetModalInstance() {
    modalInstance = null;
}

export function setupFolderToggle() {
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

document.addEventListener('DOMContentLoaded', () => {
    new Modal('createModal', '.modal-trigger', '.close', '.cancel-btn');
});
document.addEventListener('DOMContentLoaded', () => {
    initializeModal();
    setupFolderToggle();
});