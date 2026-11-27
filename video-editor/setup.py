from setuptools import setup, find_packages

setup(
    name="workspace-video-editor",
    version="2.0.0",
    description="Timeline video editing with FFmpeg WASM & PyAV.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
