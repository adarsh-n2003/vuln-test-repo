"""Application settings with dynamic environment secret loading."""
import os

API_SECRET = os.getenv("API_SECRET", "")
