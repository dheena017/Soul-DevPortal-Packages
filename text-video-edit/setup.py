from setuptools import setup, find_packages

setup(
    name="workspace-text-video-edit",
    version="2.0.0",
    description="Word-linked Tiptap transcript editor driving FFmpeg EDL cuts.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
