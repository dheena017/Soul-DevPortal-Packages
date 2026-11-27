from setuptools import setup, find_packages

setup(
    name="workspace-render-3d",
    version="2.0.0",
    description="Post-processing, Theatre.js timelines, and headless Cycles/EEVEE.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
