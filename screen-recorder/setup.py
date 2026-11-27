from setuptools import setup, find_packages

setup(
    name="workspace-screen-recorder",
    version="2.0.0",
    description="Browser MediaRecorder capture and WebM-to-MP4 remuxing.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
