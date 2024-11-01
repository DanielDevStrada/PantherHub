const { setupFolderToggle } = require('../components/homepage.js');

describe('setupFolderToggle', () => {
    beforeEach(() => {
        document.body.innerHTML = `
            <div>
                <button class="folder-btn">Toggle</button>
                <ul style="display: none;">
                    <li>Item 1</li>
                    <li>Item 2</li>
                </ul>
            </div>
        `;

        setupFolderToggle();
    });

    test('should toggle nested list display on button click', () => {
        const button = document.querySelector('.folder-btn');
        const nestedList = button.nextElementSibling;

        expect(nestedList.style.display).toBe('none');
        expect(button.classList.contains('expanded')).toBe(false);

        button.click();

        expect(nestedList.style.display).toBe('block');
        expect(button.classList.contains('expanded')).toBe(true);

        button.click();

        expect(nestedList.style.display).toBe('none');
        expect(button.classList.contains('expanded')).toBe(false);
    });

    test('should not throw error if no nested list', () => {
        document.body.innerHTML = `
            <div>
                <button class="folder-btn">Toggle</button>
            </div>
        `;

        setupFolderToggle();

        const button = document.querySelector('.folder-btn');
        expect(() => button.click()).not.toThrow();
    });

    test('should handle multiple buttons', () => {
        document.body.innerHTML = `
            <div>
                <button class="folder-btn">Toggle 1</button>
                <ul style="display: none;">
                    <li>Item 1</li>
                </ul>
                <button class="folder-btn">Toggle 2</button>
                <ul style="display: none;">
                    <li>Item 2</li>
                </ul>
            </div>
        `;

        setupFolderToggle();

        const buttons = document.querySelectorAll('.folder-btn');
        const nestedLists = document.querySelectorAll('ul');

        buttons[0].click();
        expect(nestedLists[0].style.display).toBe('block');
        expect(buttons[0].classList.contains('expanded')).toBe(true);

        buttons[1].click();
        expect(nestedLists[1].style.display).toBe('block');
        expect(buttons[1].classList.contains('expanded')).toBe(true);
    });
});