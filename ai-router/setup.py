from setuptools import setup, find_packages

setup(
    name="workspace-ai-router",
    version="2.0.0",
    description="Unified FastAPI router dispatching between Cloud APIs and local GPU inference.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "httpx"],
)
