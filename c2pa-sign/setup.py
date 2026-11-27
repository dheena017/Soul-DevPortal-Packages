from setuptools import setup, find_packages

setup(
    name="workspace-c2pa-sign",
    version="2.0.0",
    description="Client & Rust-backed C2PA provenance signing and verification.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
