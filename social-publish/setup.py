from setuptools import setup, find_packages

setup(
    name="workspace-social-publish",
    version="2.0.0",
    description="Calendar scheduler backed by APScheduler SQLite job store.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "httpx"],
)
