from setuptools import setup, find_packages

setup(
    name="workspace-media-qc",
    version="2.0.0",
    description="SSIM, PSNR, VMAF, and LUFS automated media quality checks.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic"],
)
