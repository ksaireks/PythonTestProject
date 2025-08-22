import pathlib

from setuptools import find_namespace_packages, setup

here = pathlib.Path(__file__).parent.resolve()
long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
    name="Python_Test_Project",
    version="0.0.0",
    license="",
    author="",
    author_email="",
    description="",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ksaireks/PythonTestProject",
    package_dir={"": "src"},
    py_modules=[],
    packages=find_namespace_packages(where="src"),
    python_requires=">=3.12, <4",
    install_requires=[
        "setuptools==80.9.0",
        "pre-commit==4.3.0",
        "pytest==8.4.1",
        "pytest-playwright==0.7.0",
        "attrs==25.3.0",
        "loguru==0.7.3",
        "Faker==37.5.3",
    ],
    extras_require={},
    package_data={},
)
