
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

document.addEventListener('DOMContentLoaded', initializeModal);
