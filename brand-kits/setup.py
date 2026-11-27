from setuptools import setup, find_packages

setup(
    name="workspace-brand-kits",
    version="2.0.0",
    description="Tailwind 4 @theme variables, Zustand store, fonttools & SQLite brand_kits.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
