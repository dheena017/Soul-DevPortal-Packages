from setuptools import setup, find_packages

setup(
    name="workspace-vfx-engine",
    version="2.0.0",
    description="WebGL compositing, chromakey, and MediaPipe tracking.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
