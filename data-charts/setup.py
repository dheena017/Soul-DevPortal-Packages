from setuptools import setup, find_packages

setup(
    name="workspace-data-charts",
    version="2.0.0",
    description="D3, Recharts, Remotion frame charts, Manim, Plotly & Matplotlib.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
