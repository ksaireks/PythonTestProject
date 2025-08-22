## Installation

Install env
```
conda create --name python_test_project python=3.12
conda activate python_test_project
pip install pip-tools
pip-compile
pip install -r requirements.txt
```

Install pre-commit
```
pre-commit install
```

Run pre-commit for all files
```
pre-commit run --all-files
```

Install browsers
```
playwright install chromium
sudo playwright install-deps
```
