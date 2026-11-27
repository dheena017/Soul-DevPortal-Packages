from setuptools import setup, find_packages

setup(
    name="workspace-audio-editor",
    version="2.0.0",
    description="Waveform editing, Pedalboard DSP effects, and SoundFile I/O.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
