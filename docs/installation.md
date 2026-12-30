<!--- This file has been generated from an external template. Please do not modify it directly. -->
<!--- Changes should be contributed to https://github.com/munich-quantum-toolkit/templates. -->

# Installation

MQT DDSIM is a Python package available on
[PyPI](https://pypi.org/project/mqt.ddsim/). It can be installed on all major
operating systems with all
[officially supported Python versions](https://devguide.python.org/versions/).

(uv-recommendation)=
:::::{tip}

We recommend [uv][uv], a Python package and project manager from
[Astral](https://astral.sh/), the creators of [Ruff][ruff]. You can use uv to
install Python, manage virtual environments and install packages.

If you do not have uv, run the installer for your platform:

::::{tab-set}
:sync-group: platform

:::{tab-item} Linux and macOS
:sync: unix

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

:::

:::{tab-item} Windows (PowerShell)
:sync: windows

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

:::

::::

See the [uv documentation][uv] for more information.

:::::

(virtual-environment)=

## Set Up a Virtual Environment

If you already have an active virtual environment, skip to
{ref}`install-package`. Otherwise, create and activate a virtual environment in
your project directory:

::::::{tab-set}
:sync-group: installer

:::::{tab-item} uv _(recommended)_
:sync: uv

::::{tab-set}
:sync-group: platform

:::{tab-item} Linux and macOS
:sync: unix

```bash
uv venv
source .venv/bin/activate
```

:::

:::{tab-item} Windows (PowerShell)
:sync: windows

```powershell
uv venv
.\.venv\Scripts\Activate.ps1
```

:::

::::

:::::

:::::{tab-item} {code}`pip`
:sync: pip

::::{tab-set}
:sync-group: platform

:::{tab-item} Linux and macOS
:sync: unix

```bash
python3 -m venv .venv
source .venv/bin/activate
```

:::

:::{tab-item} Windows (PowerShell)
:sync: windows

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

:::

::::

:::::

::::::

In each new terminal, run only the second command to reactivate the environment.

(install-package)=

## Install MQT DDSIM

Run the install command in the active environment:

::::{tab-set}
:sync-group: installer

:::{tab-item} uv _(recommended)_
:sync: uv

```sh
uv pip install mqt.ddsim
```

:::

:::{tab-item} {code}`pip`
:sync: pip

```sh
python -m pip install mqt.ddsim
```

:::

::::

Verify the installation by printing the installed version:

```sh
python -c "from importlib.metadata import version; print(version('mqt.ddsim'))"
```

## Integrating MQT DDSIM into Your Project

To use the MQT DDSIM Python package in your project, add it as a dependency in
your {code}`pyproject.toml` or {code}`setup.py`. This ensures the package is
installed when your project is installed.

::::{tab-set}

:::{tab-item} uv _(recommended)_

```sh
uv add mqt.ddsim
```

:::

:::{tab-item} {code}`pyproject.toml`

```toml
[project]
# ...
dependencies = ["mqt.ddsim>=<version>"]
# ...
```

:::

:::{tab-item} {code}`setup.py`

```python
from setuptools import setup

setup(
    # ...
    install_requires=["mqt.ddsim>=<version>"],
    # ...
)
```

:::

::::

(development-setup)=

## Development Setup

Set up a reproducible development environment for MQT DDSIM. This is the
recommended starting point for both bug fixes and new features. For detailed
guidelines and workflows, see {doc}`contributing`.

1. Get the code:

   ::::{tab-set}

   :::{tab-item} External Contribution

   If you do not have write access to the
   [munich-quantum-toolkit/ddsim](https://github.com/munich-quantum-toolkit/ddsim)
   repository, fork the repository on GitHub (see
   <https://docs.github.com/en/get-started/quickstart/fork-a-repo>) and clone
   your fork locally:

   ```sh
   git clone git@github.com:your_name_here/ddsim.git mqt-ddsim
   ```

   :::

   :::{tab-item} Internal Contribution

   If you have write access to the
   [munich-quantum-toolkit/ddsim](https://github.com/munich-quantum-toolkit/ddsim)
   repository, clone the repository locally:

   ```sh
   git clone git@github.com:munich-quantum-toolkit/ddsim.git mqt-ddsim
   ```

   :::

   ::::

2. Change into the project directory:

   ```sh
   cd mqt-ddsim
   ```

3. Create a branch for local development:

   ```sh
   git checkout -b name-of-your-bugfix-or-feature
   ```

   Now you can make your changes locally.

4. Install the project and its development dependencies:

   ::::{tab-set}
   :sync-group: installer

   :::{tab-item} uv _(recommended)_
   :sync: uv

   If you need to install uv, follow the
   {ref}`instructions above <uv-recommendation>`. Then run:

   ```sh
   uv sync
   ```

   :::

   :::{tab-item} {code}`pip`
   :sync: pip

   {ref}`Create and activate a virtual environment <virtual-environment>` in the
   project directory using the {code}`pip` instructions. Then install the
   project and its development dependencies:

   ```sh
   python -m pip install -U pip
   python -m pip install -e . --group dev
   ```

   :::

   ::::

5. Install pre-commit hooks to ensure code quality:

   To run the linters and formatters manually, use [Nox][nox]:

   ```sh
   uvx nox -s lint
   ```

   We recommend running these checks on every commit. Install [prek][prek] using
   one of the following methods:

   ::::{tab-set}

   :::{tab-item} Linux and macOS

   ```sh
   curl --proto '=https' --tlsv1.2 -LsSf https://github.com/j178/prek/releases/latest/download/prek-installer.sh | sh
   ```

   :::

   :::{tab-item} Windows (PowerShell)

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://github.com/j178/prek/releases/latest/download/prek-installer.ps1 | iex"
   ```

   :::

   :::{tab-item} uv

   ```sh
   uv tool install prek
   ```

   :::

   ::::

   Then run:

   ```sh
   prek install
   ```

<!-- Links -->

[nox]: <https://nox.thea.codes/en/stable/>
[prek]: <https://prek.j178.dev>
[uv]: <https://docs.astral.sh/uv/>
[ruff]: <https://docs.astral.sh/ruff/>
