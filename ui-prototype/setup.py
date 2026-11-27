from setuptools import setup, find_packages

setup(
    name="workspace-ui-prototype",
    version="2.0.0",
    description="Motion, DnD-Kit, XState, and resizable panel prototyping.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
