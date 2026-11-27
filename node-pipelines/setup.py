from setuptools import setup, find_packages

setup(
    name="workspace-node-pipelines",
    version="2.0.0",
    description="Visual React Flow DAG editor with NetworkX topological runner.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
