from verificar_readme import local_links


def test_local_links_ignore_web_and_anchors():
    text = "[local](docs/api.md#ejemplo) [web](https://example.com) [sección](#inicio)"
    assert local_links(text) == ["docs/api.md"]
