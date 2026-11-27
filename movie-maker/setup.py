from setuptools import setup, find_packages

setup(
    name="workspace-movie-maker",
    version="2.0.0",
    description="Programmatic movie & scene composition.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
