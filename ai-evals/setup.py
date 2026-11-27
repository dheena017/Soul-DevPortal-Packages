from setuptools import setup, find_packages

setup(
    name="workspace-ai-evals",
    version="2.0.0",
    description="Model latency, cost, and quality benchmark matrix.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
