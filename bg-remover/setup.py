from setuptools import setup, find_packages

setup(
    name="workspace-bg-remover",
    version="2.0.0",
    description="WASM/local background removal and mask-based object inpainting.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
