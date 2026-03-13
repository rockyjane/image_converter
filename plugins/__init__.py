# plugins/__init__.py
import os
import importlib

def load_plugins():
    plugins = []
    plugin_dir = os.path.dirname(__file__)
    for fname in os.listdir(plugin_dir):
        if fname.endswith(".py") and fname != "__init__.py":
            mod = importlib.import_module(f"plugins.{fname[:-3]}")
            plugins.append(mod)
    return plugins