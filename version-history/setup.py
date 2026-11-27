from setuptools import setup, find_packages

setup(
    name="workspace-version-history",
    version="2.0.0",
    description="Zundo/Immer undo-redo and JSON-Patch timeline revisions in SQLite WAL.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
