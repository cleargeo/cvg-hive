from setuptools import setup, find_packages

setup(
    name="cvg-hive",
    version="1.0.0",
    description="CVG Hive SDK - Post-Quantum Secured Distributed Intelligence Mesh",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Clearview Geographic LLC",
    author_email="admin@cleargeo.tech",
    url="https://github.com/clearview-geographic/cvg-hive-enterprise",
    packages=find_packages(),
    python_requires=">=3.6",
    install_requires=[],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Security :: Cryptography",
        "Topic :: System :: Distributed Computing",
    ],
    keywords="quantum cryptography distributed mesh post-quantum NIST PQC",
)
