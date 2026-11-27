from setuptools import setup, find_packages

setup(
    name="workspace-stem-splitter",
    version="2.0.0",
    description="Multi-track mute/solo player and Demucs/UVR stem isolation.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
