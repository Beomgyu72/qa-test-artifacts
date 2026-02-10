import pytest
from sut.text_utils import slugify


@pytest.mark.parametrize(
    "inp, expected",
    [
        ("Hello World", "hello-world"),
        ("  Hello   World  ", "hello-world"),
        ("Hello---World", "hello-world"),
        ("Hello, World!", "hello-world"),
        ("Café con leche", "cafe-con-leche"),
        ("100% Real", "100-real"),
        ("___", ""),  # nothing alphanumeric
        ("", ""),
    ],
)
def test_slugify_happy_and_edges(inp, expected):
    assert slugify(inp) == expected


def test_slugify_strips_dashes():
    assert slugify("-Hello-") == "hello"


def test_slugify_none_raises():
    with pytest.raises(TypeError):
        slugify(None)
