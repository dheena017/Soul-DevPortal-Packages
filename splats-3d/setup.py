from setuptools import setup, find_packages

setup(
    name="workspace-splats-3d",
    version="2.0.0",
    description="Gaussian splat viewer and Nerfstudio/gsplat/PyCOLMAP reconstruction.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
