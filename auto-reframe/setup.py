from setuptools import setup, find_packages

setup(
    name="workspace-auto-reframe",
    version="2.0.0",
    description="Safe-zone overlay with YOLO/MediaPipe subject tracking (16:9 -> 9:16).",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
