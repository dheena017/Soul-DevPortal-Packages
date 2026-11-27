from setuptools import setup, find_packages

setup(
    name="workspace-audio-maker",
    version="2.0.0",
    description="Web Audio synthesis, neural TTS voice cloning, and AI music/SFX.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
