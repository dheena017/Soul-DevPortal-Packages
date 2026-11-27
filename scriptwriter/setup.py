from setuptools import setup, find_packages

setup(
    name="workspace-scriptwriter",
    version="2.0.0",
    description="Fountain screenplay editor, DnD shot lists, and AI storyboards.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
