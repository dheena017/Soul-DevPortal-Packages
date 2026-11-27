from setuptools import setup, find_packages

setup(
    name="workspace-ai-avatars",
    version="2.0.0",
    description="3D/VRM talking avatars with MuseTalk, LatentSync, SadTalker, HeyGen & Synthesia.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "httpx"],
)
