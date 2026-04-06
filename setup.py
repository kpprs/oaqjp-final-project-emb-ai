from setuptools import setup, find_packages

setup(
    name='emotion_detection',
    version='0.1',
    packages=find_packages(),
    install_requires=[
        'requests',
        # add other dependencies here
    ],
    author='Your Name',
    description='A package for emotion detection using Watson',
    url='https://github.com/your-repo/emotion_detection',  # optional
)