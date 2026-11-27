from setuptools import setup, find_packages

setup(
    name="workspace-dataset-studio",
    version="2.0.0",
    description="Dataset curation grid with Faker/LLM generation & JSONL/Parquet export.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
