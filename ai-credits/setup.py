from setuptools import setup, find_packages

setup(
    name="workspace-ai-credits",
    version="2.0.0",
    description="Token/GPU-second usage ledger and quota dashboard in SQLite WAL.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
