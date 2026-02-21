from setuptools import setup, find_packages

setup(
    name="fastsim",
    version="0.1.0",
    description="Incremental GPU-Accelerated RTL Simulator",
    author="FastSim Team",
    packages=find_packages(),
    install_requires=[
        "click>=8.0.0",
        "tqdm>=4.62.0",
    ],
    extras_require={
        "gpu": ["pycuda>=2021.1", "numpy>=1.21.0"],
        "dev": ["pytest>=7.0.0", "pytest-cov>=3.0.0"],
    },
    entry_points={
        "console_scripts": [
            "fastsim=main:cli",
        ],
    },
    python_requires=">=3.8",
)

