import Modal from '../components/modal';
import '../components/resources_all';

describe('resources_all.js functionality', () => {
    beforeEach(() => {
        document.body.innerHTML = `
            <button class="create-btn" data-url="/some-url">Create Resource</button>
            <div id="createModal" class="modal" style="display:none;">
                <div class="modal-content">
                    <span class="close">&times;</span>
                    <div class="modal-dialog"></div>
                </div>
            </div>
        `;
    });

    it('should instantiate Modal and open the modal on button click', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        // Simulate DOMContentLoaded event
        document.dispatchEvent(new Event('DOMContentLoaded'));

        const button = document.querySelector('.create-btn');
        button.click();

        await new Promise(process.nextTick);

        const modalDialog = document.querySelector('.modal-dialog');
        expect(modalDialog.innerHTML).toBe('<p>Modal Content</p>');

        const modalElement = document.querySelector('.modal');
        expect(modalElement.style.display).toBe('block');
    });

    it('should close the modal when the close button is clicked', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        // Simulate DOMContentLoaded event
        document.dispatchEvent(new Event('DOMContentLoaded'));

        const button = document.querySelector('.create-btn');
        button.click();

        await new Promise(process.nextTick);

        const modalElement = document.querySelector('.modal');
        expect(modalElement.style.display).toBe('block');

        const closeButton = document.querySelector('.close');
        closeButton.click();

        await new Promise(process.nextTick);

        expect(modalElement.style.display).toBe('none');
    });
});