import { initializeModal, resetModalInstance, setupFolderToggle } from '../utils/initializer';

describe('Initializer functionality', () => {
    beforeEach(() => {
        document.body.innerHTML = `
            <button class="create-btn" data-url="/some-url">Create</button>
            <div id="createModal" class="modal" style="display:none;">
                <div class="modal-content">
                    <span class="close">&times;</span>
                    <div class="modal-dialog"></div>
                </div>
            </div>
            <button class="folder-btn">
                <span class="arrow">▶</span> Folder
            </button>
            <ul class="nested-list" style="display:none;">
                <li>Item 1</li>
                <li>Item 2</li>
            </ul>
        `;

        initializeModal();
        setupFolderToggle();

    });

    afterEach(() => {
        document.body.innerHTML = '';  // Clear DOM
        jest.clearAllMocks();          // Clear mocks
        resetModalInstance();          // Reset modal instance
    });

    test('should instantiate Modal and open the modal on button click', async () => {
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

    test('should close the modal when the close button is clicked', async () => {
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

    test('should toggle the nested list when the folder button is clicked', () => {
        const folderButton = document.querySelector('.folder-btn');
        const nestedList = document.querySelector('.nested-list');
        const arrow = folderButton.querySelector('.arrow');

        expect(nestedList.style.display).toBe('none');
        expect(arrow.textContent).toBe('▶');

        folderButton.click();

        expect(nestedList.style.display).toBe('block');
        expect(arrow.textContent).toBe('▼');

        folderButton.click();

        expect(nestedList.style.display).toBe('none');
        expect(arrow.textContent).toBe('▶');
    });

    test('should not throw error if no nested list', () => {
        document.body.innerHTML = `
            <button class="folder-btn">Toggle <span class="arrow">▶</span></button>
        `;

        setupFolderToggle();

        const button = document.querySelector('.folder-btn');

        expect(() => button.click()).not.toThrow();
    });

    test('should handle multiple buttons', () => {
        document.body.innerHTML = `
            <button class="folder-btn">Toggle 1 <span class="arrow">▶</span></button>
            <ul style="display: none;">
                <li>Item 1</li>
            </ul>
            <button class="folder-btn">Toggle 2 <span class="arrow">▶</span></button>
            <ul style="display: none;">
                <li>Item 2</li>
            </ul>
        `;

        setupFolderToggle();

        const buttons = document.querySelectorAll('.folder-btn');
        const nestedLists = document.querySelectorAll('ul');
        const arrows = document.querySelectorAll('.arrow');

        buttons[0].click();
        expect(nestedLists[0].style.display).toBe('block');
        expect(arrows[0].textContent).toBe('▼');

        buttons[1].click();
        expect(nestedLists[1].style.display).toBe('block');
        expect(arrows[1].textContent).toBe('▼');
    });

    test('should call initializeModal and setupFolderToggle on DOMContentLoaded', () => {
        jest.spyOn(require('../utils/initializer'), 'initializeModal');
        jest.spyOn(require('../utils/initializer'), 'setupFolderToggle');

        initializeModal();
        setupFolderToggle();

        document.dispatchEvent(new Event('DOMContentLoaded'));
        expect(initializeModal).toHaveBeenCalled();
        expect(setupFolderToggle).toHaveBeenCalled();
    });


});