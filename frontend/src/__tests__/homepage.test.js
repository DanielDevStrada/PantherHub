import { setupFolderToggle } from '../utils/initializer';
import '../pages/homepage';

jest.mock('../utils/initializer', () => ({
    setupFolderToggle: jest.fn(),
}));

describe('homepage', () => {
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
    });

    test('should call setupFolderToggle on DOMContentLoaded', () => {
        document.dispatchEvent(new Event('DOMContentLoaded'));
        expect(setupFolderToggle).toHaveBeenCalled();
    });
});