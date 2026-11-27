from setuptools import setup, find_packages

setup(
    name="workspace-ai-agents",
    version="2.0.0",
    description="Structured LLM agents, SSE streaming, scriptwriting, shot lists, and prompt enhancement.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "httpx"],
)
