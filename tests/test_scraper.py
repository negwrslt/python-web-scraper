import unittest
from unittest.mock import patch, Mock
import scraper

class TestScraper(unittest.TestCase):
    @patch('scraper.requests.get')
    def test_parse_page(self, mock_get):
        # Sample HTML with one card
        html = '''
        <html><head><title>Test</title></head><body>
        <div class="ketabchi-izq1cs">
            <span class="MuiTypography-subtitleMd">Test Book</span>
            <img src="/images/book.jpg" />
        </div>
        </body></html>'''
        mock_resp = Mock()
        mock_resp.status_code = 200
        mock_resp.text = html
        mock_get.return_value = mock_resp
        # Run main which prints output; capture stdout
        with patch('builtins.print') as mock_print:
            scraper.main()
        # Verify that print was called with expected title and image URL
        mock_print.assert_any_call('- ', 'Test Book')
        mock_print.assert_any_call('  تصویر:', 'https://ketabchi.com/images/book.jpg')

if __name__ == '__main__':
    unittest.main()
