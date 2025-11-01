import pytest


def test_import_your_python_project():
    try:
        import your_python_project           # noqa
    except ImportError:
        pytest.fail('import your_python_project failed')
