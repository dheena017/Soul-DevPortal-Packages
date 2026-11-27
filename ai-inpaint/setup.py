from setuptools import setup, find_packages

setup(
    name="workspace-ai-inpaint",
    version="2.0.0",
    description="Konva mask/motion brush with SAM2, ProPainter, Kling 4.0 & MiniMax H3.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
