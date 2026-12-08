# coding: utf-8

import sys
from setuptools import setup, find_packages

NAME = "cybersource-rest-client-python"
VERSION = "0.0.82"
# To install the library, run the following
#
# python setup.py install
#
# prerequisite: setuptools
# http://pypi.python.org/pypi/setuptools

setup(
    name=NAME,
    version=VERSION,
    description="SDK for the CyberSource REST API",
    author_email="developer@cybersource.com",
    url="https://github.com/CyberSource/cybersource-rest-client-python",
    keywords=["Payments API", "CyberSource"],
    install_requires=[
        "certifi",
        "pycryptodome",
        "DateTime",
        "setuptools>=84.1.0",
        "importlib-metadata<5.0; python_version == '3.7'",
        "importlib-metadata; python_version >= '3.8'",
        "importlib-resources<7.0; python_version == '3.7'",
        "importlib-resources; python_version >= '3.8'",
        "six",
        "urllib3-future",
        "jwcrypto",
        "cryptography",
        "pgpy",
        "standard-imghdr; python_version >= '3.13'"
    ],
    packages=find_packages(),
    include_package_data=True,
    long_description="CyberSource REST API",
    python_requires=">=3.10",
    classifiers=[
        'Intended Audience :: Developers',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ]
)

