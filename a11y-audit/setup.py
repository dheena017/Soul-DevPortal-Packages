from setuptools import setup, find_packages

setup(
    name="workspace-a11y-audit",
    version="2.0.0",
    description="WCAG contrast & axe-core accessibility auditing with Playwright.",
    packages=find_packages(include=["internal*", "external*"]),
    include_package_data=True,
    install_requires=["fastapi", "pydantic", "aiosqlite"],
)
