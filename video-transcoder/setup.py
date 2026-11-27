from setuptools import setup, find_packages

setup(
    name="workspace-video-transcoder",
    version="2.0.0",
    description="Hardware-accelerated NVENC/VAAPI/VideoToolbox & HLS transcoding.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
