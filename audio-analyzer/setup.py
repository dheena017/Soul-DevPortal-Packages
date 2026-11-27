from setuptools import setup, find_packages

setup(
    name="workspace-audio-analyzer",
    version="2.0.0",
    description="Meyda spectral features, Librosa/Essentia/Aubio beat & pitch analysis.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
