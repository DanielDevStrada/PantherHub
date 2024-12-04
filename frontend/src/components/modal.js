class Modal {
    constructor(modalId, triggerSelector, closeSelector, cancelSelector) {
        this.modal = document.getElementById(modalId);
        this.triggers = document.querySelectorAll(triggerSelector);
        this.closeBtn = this.modal.querySelector(closeSelector);
        this.cancelBtn = this.modal.querySelector(cancelSelector);

        this.init();
    }

    init() {
        this.triggers.forEach(trigger => {
            trigger.addEventListener('click', (event) => {
                const url = trigger.getAttribute('data-url');
                this.open(url);
            });
        });

        this.closeBtn.addEventListener('click', () => {
            this.close();
        });

         if (this.cancelBtn) {
            this.cancelBtn.addEventListener('click', (event) => {
                event.preventDefault();
                this.close();
            });
        }

        window.addEventListener('click', (event) => {
            if (event.target === this.modal) {
                this.close();
            }
        });
    }

    open(url) {
        fetch(url)
            .then(response => response.text())
            .then(html => {
                const modalDialog = this.modal.querySelector('.modal-dialog');
                modalDialog.innerHTML = html;
                this.modal.style.display = 'block';
            })
            .catch(error => console.error('Error loading modal content:', error));
    }

    close() {
        this.modal.style.display = 'none';

        // Clear modal content
        const modalDialog = this.modal.querySelector('.modal-dialog');
        modalDialog.innerHTML = '';
    }
}

export default Modal;