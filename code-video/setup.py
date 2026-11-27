from setuptools import setup, find_packages

setup(
    name="workspace-code-video",
    version="2.0.0",
    description="Shiki Magic Move, Remotion, Manim, Pygments & Playwright capture.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
