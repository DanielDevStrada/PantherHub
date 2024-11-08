import { initializeModal, resetModalInstance } from '../pages/resources_all';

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

        resetModalInstance();

        initializeModal();
    });

    afterEach(() => {
        document.body.innerHTML = '';  // Clear DOM
        jest.clearAllMocks();          // Clear mocks
        resetModalInstance();          // Reset modal instance
    });

    it('should instantiate Modal and open the modal on button click', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        const button = document.querySelector('.create-btn');
        button.click();

        await new Promise(process.nextTick);

        const modalDialog = document.querySelector('.modal-dialog');
        expect(modalDialog.innerHTML).toBe('<p>Modal Content</p>');

        const modalElement = document.querySelector('.modal');
        expect(window.getComputedStyle(modalElement).display).toBe('block');
    });

    it('should close the modal when the close button is clicked', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        const button = document.querySelector('.create-btn');
        button.click();

        await new Promise(process.nextTick);

        const modalElement = document.querySelector('.modal');
        expect(window.getComputedStyle(modalElement).display).toBe('block');

        const closeButton = document.querySelector('.close');
        closeButton.click();

        await new Promise(process.nextTick);

        expect(window.getComputedStyle(modalElement).display).toBe('none');
    });
});
