from setuptools import setup, find_packages

setup(
    name="workspace-frame-review",
    version="2.0.0",
    description="On-frame Konva annotations synced via FastAPI WebSockets & SQLite WAL.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
