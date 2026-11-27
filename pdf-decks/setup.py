from setuptools import setup, find_packages

setup(
    name="workspace-pdf-decks",
    version="2.0.0",
    description="React-PDF, PDF.js, WeasyPrint, python-pptx, and PyMuPDF.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
