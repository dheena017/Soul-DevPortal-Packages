from setuptools import setup, find_packages

setup(
    name="workspace-render-queue",
    version="2.0.0",
    description="SSE-monitored Huey/tinyjobs render queue backed by SQLite WAL.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
