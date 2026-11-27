from setuptools import setup, find_packages

setup(
    name="workspace-stock-media",
    version="2.0.0",
    description="Infinite-scroll Pexels, Unsplash, Pixabay & Freesound proxy with SQLite cache.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "httpx", "aiosqlite"],
)
