from setuptools import setup, find_packages

setup(
    name="workspace-media-proxy",
    version="2.0.0",
    description="IndexedDB client cache, HLS.js, and ultrafast 720p/540p FFmpeg proxies.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
