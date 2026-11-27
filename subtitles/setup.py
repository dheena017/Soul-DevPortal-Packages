from setuptools import setup, find_packages

setup(
    name="workspace-subtitles",
    version="2.0.0",
    description="Word-level ASR, VTT/SRT captions, and transcription.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
