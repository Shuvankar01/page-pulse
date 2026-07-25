from app.services.parser import parse_html

def test_parse_html_basic():
    html = """
    <html>
        <head>
            <title>Test Title</title>
            <meta name="description" content="Test Description">
        </head>
        <body>
            <h1>Heading 1</h1>
            <h1>Heading 2</h1>
            <img src="test.jpg" alt="test">
            <img src="test2.jpg">
            <img src="test3.jpg" alt="   ">
            <p>This is a test paragraph.</p>
        </body>
    </html>
    """
    result = parse_html(html)
    assert result["title"] == "Test Title"
    assert result["meta_description"] == "Test Description"
    assert result["h1_count"] == 2
    assert result["images_missing_alt"] == 2
    
    # "Test Title Heading 1 Heading 2 This is a test paragraph." = 11 words
    assert result["word_count"] == 11

def test_parse_html_script_style_ignored():
    html = """
    <html>
        <body>
            <script>const x = "Ignore me completely";</script>
            <style>body { color: red; }</style>
            <!-- Comment that should be ignored -->
            <p>Only these words matter.</p>
        </body>
    </html>
    """
    result = parse_html(html)
    assert result["word_count"] == 4
