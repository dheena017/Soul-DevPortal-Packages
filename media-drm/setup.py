from setuptools import setup, find_packages

setup(
    name="workspace-media-drm",
    version="2.0.0",
    description="WebCrypto + HLS AES-128 segment encryption and signed URLs.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
