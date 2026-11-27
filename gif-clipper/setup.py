from setuptools import setup, find_packages

setup(
    name="workspace-gif-clipper",
    version="2.0.0",
    description="Palette-optimized GIF, sticker, and short clip exporter.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
