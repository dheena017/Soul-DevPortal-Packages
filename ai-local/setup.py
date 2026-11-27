from setuptools import setup, find_packages

setup(
    name="workspace-ai-local",
    version="2.0.0",
    description="Open-weight model runner for local CUDA/ONNX GPUs and browser WebGPU/WASM.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
