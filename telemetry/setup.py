from setuptools import setup, find_packages

setup(
    name="workspace-telemetry",
    version="2.0.0",
    description="Web Vitals, ErrorBoundary, psutil CPU/GPU VRAM & SSE health.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
