const { setupFolderToggle } = require('../pages/homepage.js');

describe('setupFolderToggle', () => {
    beforeEach(() => {
        document.body.innerHTML = `
            <div>
                <button class="folder-btn">Toggle <span class="arrow">▶</span></button>
                <ul style="display: none;">
                    <li>Item 1</li>
                    <li>Item 2</li>
                </ul>
            </div>
        `;

        setupFolderToggle();
    });

    test('should toggle nested list display and arrow icon on button click', () => {
        const button = document.querySelector('.folder-btn');
        const nestedList = button.nextElementSibling;
        const arrow = button.querySelector('.arrow');

        // assert
        expect(nestedList.style.display).toBe('none');
        expect(arrow.textContent).toBe('▶');

        // act
        button.click();

        // assert
        expect(nestedList.style.display).toBe('block');
        expect(arrow.textContent).toBe('▼');

        // act
        button.click();

        // assert
        expect(nestedList.style.display).toBe('none');
        expect(arrow.textContent).toBe('▶');
    });

    test('should not throw error if no nested list', () => {
        document.body.innerHTML = `
            <div>
                <button class="folder-btn">Toggle <span class="arrow">▶</span></button>
            </div>
        `;

        setupFolderToggle();

        const button = document.querySelector('.folder-btn');

        // act and assert
        expect(() => button.click()).not.toThrow();
    });

    test('should handle multiple buttons', () => {
        document.body.innerHTML = `
            <div>
                <button class="folder-btn">Toggle 1 <span class="arrow">▶</span></button>
                <ul style="display: none;">
                    <li>Item 1</li>
                </ul>
                <button class="folder-btn">Toggle 2 <span class="arrow">▶</span></button>
                <ul style="display: none;">
                    <li>Item 2</li>
                </ul>
            </div>
        `;

        setupFolderToggle();

        const buttons = document.querySelectorAll('.folder-btn');
        const nestedLists = document.querySelectorAll('ul');
        const arrows = document.querySelectorAll('.arrow');

        // act
        buttons[0].click();

        // assert
        expect(nestedLists[0].style.display).toBe('block');
        expect(arrows[0].textContent).toBe('▼');

        // act
        buttons[1].click();

        // assert
        expect(nestedLists[1].style.display).toBe('block');
        expect(arrows[1].textContent).toBe('▼');
    });
});