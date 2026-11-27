from setuptools import setup, find_packages

setup(
    name="workspace-branch-video",
    version="2.0.0",
    description="React Flow branch builder, HTML5 video overlay, and SQLite analytics.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
