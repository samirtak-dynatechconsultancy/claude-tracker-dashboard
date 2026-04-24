"""Vercel serverless entry.

``@vercel/python`` inspects this module for an ASGI ``app`` symbol and
proxies incoming requests into it. Everything else — routing, static
file serving, auth — is handled by the FastAPI app in ``main.py`` at
repo root.
"""

import os
import sys

# Vercel invokes this file from `api/`; make the repo root importable so
# `from main import app` resolves against the sibling main.py.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app  # noqa: E402,F401 — re-exported for @vercel/python
