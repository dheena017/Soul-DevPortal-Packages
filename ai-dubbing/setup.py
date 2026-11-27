from setuptools import setup, find_packages

setup(
    name="workspace-ai-dubbing",
    version="2.0.0",
    description="ASR + translation + voice-cloned dubbing track synchronization.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
