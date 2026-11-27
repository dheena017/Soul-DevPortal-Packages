from setuptools import setup, find_packages

setup(
    name="workspace-motion-2d",
    version="2.0.0",
    description="2D motion graphics, Lottie, Rive, and UI animation.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
