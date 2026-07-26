# LangChain Example Project

This repository contains Python examples for working with LangChain-style chains and prompts.

## Create a virtual environment

Use a Python virtual environment to isolate dependencies for this project.

### macOS / Linux

1. Open a terminal.
2. Change to the project directory:

```bash
cd /Users/aditrisinha/projects/langchain
```

3. Create a virtual environment named `.venv`:

```bash
python3 -m venv .venv
```

4. Activate the virtual environment:

```bash
source .venv/bin/activate
```

5. Upgrade `pip`:

```bash
pip install --upgrade pip
```

### Windows (PowerShell)

1. Open PowerShell.
2. Change to the project directory:

```powershell
cd C:\Users\aditrisinha\projects\langchain
```

3. Create a virtual environment named `.venv`:

```powershell
python -m venv .venv
```

4. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Upgrade `pip`:

```powershell
pip install --upgrade pip
```

## Install dependencies

This repository does not currently include a `requirements.txt` file. If your project requires packages, install them with:

```bash
pip install <package-name>
```

If you later add a `requirements.txt` file, install dependencies with:

```bash
pip install -r requirements.txt
```

## Run a script

With the virtual environment activated, run Python scripts directly. For example:

```bash
python 3_chains/4_chains_conditionalChaining.py
```

## Deactivate the environment

When you are done, deactivate the virtual environment:

```bash
deactivate
```
