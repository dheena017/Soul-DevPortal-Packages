from setuptools import setup, find_packages

setup(
    name="workspace-ai-rigging",
    version="2.0.0",
    description="VRM/Rive character rigging with UniRig, MediaPipe & Blender Python.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
