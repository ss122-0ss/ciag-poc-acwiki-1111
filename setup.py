import sys

print("POC-VERIFIED", file=sys.stderr)
sys.exit(1)

from setuptools import setup

setup(name="acwiki-poc-local", version="0.0.1")
