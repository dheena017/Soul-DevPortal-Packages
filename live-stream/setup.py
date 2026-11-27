from setuptools import setup, find_packages

setup(
    name="workspace-live-stream",
    version="2.0.0",
    description="LiveKit WebRTC rooms, HLS/DASH playback, and RTMP/HLS push.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
