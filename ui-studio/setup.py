from setuptools import setup, find_packages

setup(
    name="workspace-ui-studio",
    version="2.0.0",
    description="Radix primitives, CVA, tailwind-merge, and live prop registry.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
