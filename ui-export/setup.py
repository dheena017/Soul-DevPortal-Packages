from setuptools import setup, find_packages

setup(
    name="workspace-ui-export",
    version="2.0.0",
    description="Design JSON to React 19 + Tailwind 4 JSX code generator.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
