import importlib


def test_library_service_imports():
    module = importlib.import_module("services.library_service")
    assert hasattr(module, "add_book")
