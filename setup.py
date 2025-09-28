from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="anime_recommendation",
    version="0.1",
    author='ram',
    packages=find_packages(),
    install_requires=requirements,
)
