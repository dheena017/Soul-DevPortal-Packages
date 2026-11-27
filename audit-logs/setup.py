from setuptools import setup, find_packages

setup(
    name="workspace-audit-logs",
    version="2.0.0",
    description="Immutable SQLite WAL audit log viewer with PII masking.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
