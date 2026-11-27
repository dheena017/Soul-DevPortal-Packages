from setuptools import setup, find_packages

setup(
    name="workspace-podcast-studio",
    version="2.0.0",
    description="Browser voice capture and LUFS loudness mastering.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
