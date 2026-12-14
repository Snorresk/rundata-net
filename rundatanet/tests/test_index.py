from django.template.loader import render_to_string
from django.test import SimpleTestCase


class TestIndexTemplate(SimpleTestCase):
    def test_title(self):
        content = render_to_string("runes/index.html")
        assert "<title>Rundata-net: Search Scandinavian Runic Inscriptions Online</title>" in content
