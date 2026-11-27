from setuptools import setup, find_packages

setup(
    name="workspace-image-upscaler",
    version="2.0.0",
    description="4x super-resolution, face restoration, and denoising.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
