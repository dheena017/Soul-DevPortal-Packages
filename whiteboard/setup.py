from setuptools import setup, find_packages

setup(
    name="workspace-whiteboard",
    version="2.0.0",
    description="Infinite canvas whiteboarding, diagrams, and SQLite JSON graphs.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
