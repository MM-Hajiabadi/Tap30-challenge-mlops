from setuptools import find_packages, setup

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Tap30-challenge-mlops",
    version="0.1.0",
    author="Mohammad Mahdi HajiAbadi",
    packages=find_packages(),
    install_requires=requirements,
)
