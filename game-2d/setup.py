from setuptools import setup, find_packages

setup(
    name="workspace-game-2d",
    version="2.0.0",
    description="PixiJS/Phaser 2D canvas, tilemaps, and sprite-atlas packer.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
