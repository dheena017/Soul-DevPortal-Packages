from setuptools import setup, find_packages

setup(
    name="workspace-auth-rbac",
    version="2.0.0",
    description="Zod/Router guards with FastAPI JWT/Argon2 RBAC in SQLite WAL.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
