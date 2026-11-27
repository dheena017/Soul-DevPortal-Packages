from setuptools import setup, find_packages

setup(
    name="workspace-media-info",
    version="2.0.0",
    description="MediaInfo.js, EXIF, FFprobe, and pymediainfo inspection.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
