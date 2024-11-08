import Modal from '../components/modal';

describe('Modal functionality', () => {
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

afterEach(() => {
    document.body.innerHTML = '';  // Reset the DOM after each test
    jest.clearAllMocks();  // Clear any mock state
});

    it('should open the modal and load content on button click', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        const modal = new Modal('createModal', '.create-btn', '.close');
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

        const modal = new Modal('createModal', '.create-btn', '.close');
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


    it('should not open modal if fetch fails', async () => {
        global.fetch = jest.fn().mockRejectedValue(new Error('Fetch failed'));

        const modal = new Modal('createModal', '.create-btn', '.close');
        const button = document.querySelector('.create-btn');

        button.click();

        await new Promise(resolve => setTimeout(resolve, 100)); // Add a delay to ensure fetch failure is handled

        const modalElement = document.querySelector('.modal');
        expect(modalElement.style.display).toBe('none');
    });

    it('should persist modal data after closing and reopening', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        const modal = new Modal('createModal', '.create-btn', '.close');
        const button = document.querySelector('.create-btn');

        button.click();
        await new Promise(process.nextTick);

        let modalDialog = document.querySelector('.modal-dialog');
        expect(modalDialog.innerHTML).toBe('<p>Modal Content</p>');

        const closeButton = document.querySelector('.close');
        closeButton.click();
        await new Promise(process.nextTick);

        button.click();
        await new Promise(process.nextTick);

        modalDialog = document.querySelector('.modal-dialog');
        expect(modalDialog.innerHTML).toBe('<p>Modal Content</p>');
    });

        it('should close the modal when clicking outside of the modal content', async () => {
        global.fetch = jest.fn().mockResolvedValue({
            text: () => Promise.resolve('<p>Modal Content</p>'),
        });

        const modal = new Modal('createModal', '.create-btn', '.close');
        const button = document.querySelector('.create-btn');

        button.click();
        await new Promise(process.nextTick);

        const modalElement = document.querySelector('.modal');
        expect(modalElement.style.display).toBe('block');

        const event = new MouseEvent('click', { bubbles: true, cancelable: true });
        Object.defineProperty(event, 'target', { value: modalElement });
        window.dispatchEvent(event);

        await new Promise(process.nextTick);

        expect(modalElement.style.display).toBe('none');
    });
});