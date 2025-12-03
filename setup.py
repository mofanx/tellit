import io
from tellit.cli import entry
import os
import sys

from setuptools import Command, find_packages, setup

# import tellit

with open("README.md", "r") as fh:
    long_description = fh.read()

setup(
    name="tellit",
    version="0.3.43",
    author="Mustafa Mohamed",
    author_email="ms7mohamed@gmail.com",
    description="Cross-platform desktop notification library for Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mofanx/tellit",
    python_requires=">=3.6.0",
    packages=find_packages(
        exclude=["testing", "*.testing", "*.testing.*", "testing.*", "tests"]
    ),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    entry_points={"console_scripts": ["tellit = tellit.cli:entry"]},
    include_package_data=True,
    install_requires=["loguru", "jeepney ; platform_system=='Linux'"],
)
