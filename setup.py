from setuptools import setup, find_packages

setup(
    name="ctg_viz",
    version="0.1.0",
    description="Basic visualization and preprocessing tools for EDA.",
    author="Tu Nombre",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "matplotlib",
        "seaborn",
    ],
    python_requires=">=3.8",
)
