from setuptools import setup, find_packages

setup(
    name="workspace-batch-render",
    version="2.0.0",
    description="CSV-driven Remotion batch rendering on Huey SQLite queue.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
