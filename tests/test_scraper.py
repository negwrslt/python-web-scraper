import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import scraper

import unittest
from unittest.mock import patch, Mock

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
        # Verify that the title appears in output; accept any print call containing the title
        self.assertTrue(any('Test Book' in str(call) for call in mock_print.call_args_list))
        # Verify image URL printed
        self.assertTrue(any('https://ketabchi.com/images/book.jpg' in str(call) for call in mock_print.call_args_list))

if __name__ == '__main__':
    unittest.main()
