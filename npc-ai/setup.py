from setuptools import setup, find_packages

setup(
    name="workspace-npc-ai",
    version="2.0.0",
    description="React Flow dialogue trees with LLM memory in SQLite WAL.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
