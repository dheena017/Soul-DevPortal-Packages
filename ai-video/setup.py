from setuptools import setup, find_packages

setup(
    name="workspace-ai-video",
    version="2.0.0",
    description="Local (LTX-2.5, Wan 2.2, HunyuanVideo, CogVideoX) & Cloud (Veo 3.1, Seedance, Kling, Runway).",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "httpx"],
)
