from setuptools import setup, find_packages

setup(
    name="workspace-core",
    version="2.0.0",
    description="React 19, Vite 8, Tailwind 4, TanStack Query, Zustand, FastAPI, Uvicorn & SQLite WAL foundation.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi[standard]", "uvicorn[standard]", "sqlalchemy[asyncio]", "aiosqlite", "alembic", "pydantic-settings", "httpx"],
)
