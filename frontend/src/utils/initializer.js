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


document.addEventListener('DOMContentLoaded', () => {
    new Modal('createModal', '.modal-trigger', '.close', '.cancel-btn');
});
document.addEventListener('DOMContentLoaded', () => {
    initializeModal();
    setupFolderToggle();
});