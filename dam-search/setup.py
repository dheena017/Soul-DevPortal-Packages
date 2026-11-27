from setuptools import setup, find_packages

setup(
    name="workspace-dam-search",
    version="2.0.0",
    description="Virtual asset grid with sqlite-vec, OpenCLIP, and sentence-transformers.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
