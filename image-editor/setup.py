from setuptools import setup, find_packages

setup(
    name="workspace-image-editor",
    version="2.0.0",
    description="Crop, filters, and high-speed pyvips/OpenCV image transforms.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
