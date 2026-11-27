from setuptools import setup, find_packages

setup(
    name="workspace-audio-cleanup",
    version="2.0.0",
    description="RNNoise WASM suppression and DeepFilterNet vocal cleanup.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
