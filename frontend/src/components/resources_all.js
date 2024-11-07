import Modal from './modal.js';

function initializeModal() {
    const createButton = document.querySelector('.create-btn');
    const modal = new Modal('createModal', '.create-btn', '.close');  // Instantiate Modal
    createButton.addEventListener('click', () => {
        modal.open();  // Assuming open is a method inside the Modal class to show the modal
    });
}

document.addEventListener('DOMContentLoaded', initializeModal);
