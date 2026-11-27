from setuptools import setup, find_packages

setup(
    name="workspace-ui-tokens",
    version="2.0.0",
    description="Tailwind 4 @theme token manager and CSS variable compiler.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
