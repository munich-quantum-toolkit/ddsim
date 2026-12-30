<!-- Entries in each category are sorted by merge time, with the latest PRs appearing first. -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on a mixture of [Keep a Changelog] and [Common Changelog].
This project adheres to [Semantic Versioning], with the exception that minor
releases may include breaking changes.

## [Unreleased]

## [3.0.0] - 2026-12-30

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#300)._

### Added

- ✨ Support QIR Base Profile and Adaptive Profile programs in compiled form,
  LLVM text, or bitcode for sampling and eligible statevector extraction
  ([#1060]) ([**@burgholzer**])

### Changed

- ⬆️ Update [munich-quantum-toolkit/workflows] to `v3.0.0` ([#1089])
  ([**@denialhaag**])
- ♻️ Delegate simulation to MQT Core 4 and publish a pure Python package
  ([#1060], [#1119]) ([**@burgholzer**], [**@denialhaag**])
- ♻️ Replace `DDSIMProvider` and Qiskit sampling backends with
  `SamplingSimulatorBackend`, an alias for MQT Core's `DDSIMBackend` that
  requires explicit measurements ([#1060]) ([**@burgholzer**])
- ♻️ Replace primitive wrappers with `backend.sampler()` for Sampler V2,
  `DDEstimator` for exact expectations, and `backend.estimator()` for sampled
  Estimator V2 ([#1060]) ([**@burgholzer**])
- ♻️ Provide statevectors and unitaries through `simulate` and
  `build_functionality` instead of dedicated Qiskit backends ([#1060])
  ([**@burgholzer**])
- ⬆️ Require Python 3.11.5 or newer ([#1075]) ([**@denialhaag**])
- ⬆️ Require Qiskit 2.5 or newer ([#1060]) ([**@burgholzer**])

### Removed

- 🔥 Remove the attribute for querying the version of the Python package
  ([#1091]) ([**@denialhaag**])
- 🔥 Remove native simulator classes, the C++ library, and the interface based
  on MQT Core 3's `QuantumComputation`, including HSF, path, noise, and
  specialized algorithm simulators ([#1060]) ([**@burgholzer**])
- 🔥 Remove command-line executables ([#1060]) ([**@burgholzer**])

## [2.7.0] - 2026-10-12

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#270)._

### Added

- 👷 Enable testing on Python 3.15 ([#1030]) ([**@denialhaag**])

### Changed

- ⬆️ Update `mqt-core` to version 3.11.0 ([#1033]) ([**@denialhaag**])
- ⬆️ Update `clang-tidy` to version 23 ([#1019]) ([**@denialhaag**])

## [2.6.0] - 2026-09-12

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#260)._

### Added

- ✨ Add deterministic control-dependency qubit ordering for ideal circuit
  simulation and track input/output layouts in `CircuitSimulator` ([#407])
  ([**@DuenzingerClaudia**], [**@denialhaag**], [**@burgholzer**])

### Changed

- 🔧 Use Ninja and shared CMake presets on all platforms, removing `-windows`
  from preset names ([#1004]) ([**@denialhaag**])
- 💥 Require CMake 3.28 or newer for source builds and embedded projects
  ([#998]) ([**@burgholzer**])
- ⬆️ Update `mqt-core` to version 3.10.0 ([#995]) ([**@denialhaag**])
- ⬆️ Update `nanobind` to version 3.0.1 ([#995]) ([**@denialhaag**])
- 💥 Require Python 3.11 or newer ([#976]) ([**@denialhaag**])
- 📦 Publish one split-mode `cp311-abi3` wheel for GIL-enabled CPython 3.11 and
  newer ([#995]) ([**@denialhaag**])
- 📦 Publish one `cp315-abi3t` wheel for free-threaded CPython 3.15 and newer
  ([#995]) ([**@denialhaag**])
- 💥 Raise the minimum Qiskit version from 1.1.0 to 2.1.0 ([#995])
  ([**@denialhaag**])
- ♻️ Own the circuit generators and DD gate matrices used by the command-line
  interface, tests, and noise simulation ([#995]) ([**@denialhaag**])
- ♻️ Normalize circuits with `QuantumComputation` member operations ([#995])
  ([**@simon1hofmann**])
- 💥 Drop support for x86 macOS and stop publishing the respective wheels
  ([#976]) ([**@denialhaag**])
- ⬆️ Raise the macOS deployment target to 13.3 to enable `std::format` in libc++
  ([#976]) ([**@denialhaag**])
- ♻️ Own recursive unitary construction ([#975]) ([**@simon1hofmann**])

## [2.5.0] - 2026-08-20

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#250)._

### Added

- 🐍 Start building CPython 3.15 wheels ([#944]) ([**@denialhaag**])

### Changed

- ⬆️ Update `mqt-core` to version 3.9.0 ([#966]) ([**@denialhaag**])
- ⬆️ Update `nanobind` to version 2.15.0 ([#966]) ([**@denialhaag**])
- ➕ Depend on `nlohmann_json` directly instead of relying on `mqt-core` to
  provide it ([#955]) ([**@denialhaag**])
- ♻️ Own the noise-functionality test RNG ([#954]) ([**@simon1hofmann**])
- 🚚 Vendor density-matrix DD support used by the noise-aware simulators, as it
  will be removed from `mqt-core` in version 4.0.0 ([#940]) ([**@denialhaag**])

## [2.4.0] - 2026-07-09

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#240)._

### Added

- 🚸 Add [CMake presets] to provide a standardized and reproducible way to
  configure builds ([#871]) ([**@denialhaag**])

### Changed

- ⬆️ Update `mqt-core` to version 3.7.0 ([#911]) ([**@denialhaag**])
- ⬆️ Update `nanobind` to version 2.13.0 ([#911]) ([**@denialhaag**])
- ⬆️ Update [munich-quantum-toolkit/workflows] to version `v2.0.1` ([#871])
  ([**@denialhaag**])

### Removed

- 📝 Remove support for generating LaTeX documentation ([#912])
  ([**@denialhaag**])

## [2.3.0] - 2026-05-13

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#230)._

### Changed

- ⬆️ Update `mqt-core` to version 3.6.0 ([#847]) ([**@burgholzer**])
- ⬆️ Update `nanobind` to version 2.12.0 ([#847]) ([**@burgholzer**])

## [2.2.0] - 2026-02-19

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#220)._

### Changed

- ⬆️ Update `mqt-core` to version 3.4.1 ([#779]) ([**@denialhaag**])
- ⬆️ Update `nanobind` to version 2.11.0 ([#779]) ([**@denialhaag**])
- 🔧 Replace `mypy` with `ty` ([#770]) ([**@denialhaag**])
- ♻️ Migrate Python bindings from `pybind11` to `nanobind` ([#766], [#773])
  ([**@denialhaag**])
- 📦️ Provide Stable ABI wheels for Python 3.12+ ([#766]) ([**@denialhaag**])
- 👷 Stop testing on `ubuntu-22.04` and `ubuntu-22.04-arm` runners ([#740])
  ([**@denialhaag**])
- 👷 Stop testing with `clang-19` and start testing with `clang-21` ([#740])
  ([**@denialhaag**])
- 👷 Fix macOS tests with Homebrew Clang via new
  `munich-quantum-toolkit/workflows` version ([#740]) ([**@denialhaag**])
- 👷 Re-enable macOS tests with GCC by disabling module scanning ([#740])
  ([**@denialhaag**])

### Removed

- 🔥 Remove wheel builds for Python 3.13t ([#740]) ([**@denialhaag**])

## [2.1.0] - 2025-10-15

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#210)._

### Added

- ✨ Add support for Qiskit's `IfElse` operations ([#681]) ([**@denialhaag**])
- 👷 Enable testing on Python 3.14 ([#674]) ([**@denialhaag**])

### Changed

- ⬆️ Bump minimum required `mqt-core` version to `3.3.1` ([#681])
  ([**@denialhaag**])

### Removed

- 🔥 Drop support for Python 3.9 ([#645]) ([**@denialhaag**])

## [2.0.0] - 2025-08-04

_If you are upgrading: please see [`UPGRADING.md`](UPGRADING.md#200)._

### Added

- 🐍 Start building CPython 3.14 wheels ([#608]) ([**@denialhaag**])
- ✨ Add Windows 11 ARM64 wheels and C++ testing ([#556]) ([**@burgholzer**])

### Changed

- ♻️ Streamline names of Python modules and classes ([#614]) ([**@denialhaag**])
- ⬆️ Bump minimum required `mqt-core` version to `3.2.1` ([#610])
  ([**@denialhaag**])
- ⬆️ Require C++20 ([#610]) ([**@denialhaag**])
- ✨ Expose enums to Python via `pybind11`'s new (`enum.Enum`-compatible)
  `py::native_enum` ([#607]) ([**@denialhaag**])
- ⬆️ Bump minimum required `mqt-core` version to `3.1.0` ([#591])
  ([**@denialhaag**])
- ⬆️ Bump minimum required `pybind11` version to `3.0.0` ([#591])
  ([**@denialhaag**])
- ♻️ Move the C++ code for the Python bindings to the top-level `bindings`
  directory ([#567]) ([**@denialhaag**])
- ♻️ Move all Python code (no tests) to the top-level `python` directory
  ([#567]) ([**@denialhaag**])
- ⬆️ Support Qiskit 2.0 ([#571]) ([**@denialhaag**])
- 🚚 Move MQT DDSIM to the [munich-quantum-toolkit] GitHub organization
- ♻️ Use the `mqt-core` Python package for handling circuits ([#336])
  ([**@burgholzer**])
- ⬆️ Bump minimum required CMake version to `3.24.0` ([#538])
  ([**@burgholzer**])
- 📝 Rework existing project documentation ([#556]) ([**@burgholzer**])

### Removed

- 🔥 Remove methods for querying maximum node count ([#591]) ([**@denialhaag**])
- 🔥 Remove the TN flow from the path simulator ([#336]) ([**@burgholzer**])
- 🔥 Remove some superfluous C++ executables ([#336]) ([**@burgholzer**])
- 🔥 Remove support for `.real`, `.qc`, `.tfc`, and `GRCS` files ([#538])
  ([**@burgholzer**])

### Fixed

- 🚸 Increase binary compatibility between `mqt-ddsim` and `mqt-core` ([#606])
  ([**@denialhaag**])

## [1.24.0] - 2024-10-10

_📚 Refer to the [GitHub Release Notes] for previous changelogs._

<!-- Version links -->

[unreleased]: https://github.com/munich-quantum-toolkit/ddsim/compare/v3.0.0...HEAD
[3.0.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v3.0.0
[2.7.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.7.0
[2.6.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.6.0
[2.5.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.5.0
[2.4.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.4.0
[2.3.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.3.0
[2.2.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.2.0
[2.1.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.1.0
[2.0.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v2.0.0
[1.24.0]: https://github.com/munich-quantum-toolkit/ddsim/releases/tag/v1.24.0

<!-- PR links (sorted by PR number in descending order) -->

[#1119]: https://github.com/munich-quantum-toolkit/ddsim/pull/1119
[#1091]: https://github.com/munich-quantum-toolkit/ddsim/pull/1091
[#1089]: https://github.com/munich-quantum-toolkit/ddsim/pull/1089
[#1075]: https://github.com/munich-quantum-toolkit/ddsim/pull/1075
[#1060]: https://github.com/munich-quantum-toolkit/ddsim/pull/1060
[#1033]: https://github.com/munich-quantum-toolkit/ddsim/pull/1033
[#1030]: https://github.com/munich-quantum-toolkit/ddsim/pull/1030
[#1019]: https://github.com/munich-quantum-toolkit/ddsim/pull/1019
[#1004]: https://github.com/munich-quantum-toolkit/ddsim/pull/1004
[#998]: https://github.com/munich-quantum-toolkit/ddsim/pull/998
[#995]: https://github.com/munich-quantum-toolkit/ddsim/pull/995
[#976]: https://github.com/munich-quantum-toolkit/ddsim/pull/976
[#975]: https://github.com/munich-quantum-toolkit/ddsim/pull/975
[#966]: https://github.com/munich-quantum-toolkit/ddsim/pull/966
[#955]: https://github.com/munich-quantum-toolkit/ddsim/pull/955
[#954]: https://github.com/munich-quantum-toolkit/ddsim/pull/954
[#944]: https://github.com/munich-quantum-toolkit/ddsim/pull/944
[#940]: https://github.com/munich-quantum-toolkit/ddsim/pull/940
[#912]: https://github.com/munich-quantum-toolkit/ddsim/pull/912
[#911]: https://github.com/munich-quantum-toolkit/ddsim/pull/911
[#871]: https://github.com/munich-quantum-toolkit/ddsim/pull/871
[#847]: https://github.com/munich-quantum-toolkit/ddsim/pull/847
[#779]: https://github.com/munich-quantum-toolkit/ddsim/pull/779
[#773]: https://github.com/munich-quantum-toolkit/ddsim/pull/773
[#770]: https://github.com/munich-quantum-toolkit/ddsim/pull/770
[#766]: https://github.com/munich-quantum-toolkit/ddsim/pull/766
[#740]: https://github.com/munich-quantum-toolkit/ddsim/pull/740
[#681]: https://github.com/munich-quantum-toolkit/ddsim/pull/681
[#674]: https://github.com/munich-quantum-toolkit/ddsim/pull/674
[#645]: https://github.com/munich-quantum-toolkit/ddsim/pull/645
[#614]: https://github.com/munich-quantum-toolkit/ddsim/pull/614
[#610]: https://github.com/munich-quantum-toolkit/ddsim/pull/610
[#608]: https://github.com/munich-quantum-toolkit/ddsim/pull/608
[#607]: https://github.com/munich-quantum-toolkit/ddsim/pull/607
[#606]: https://github.com/munich-quantum-toolkit/ddsim/pull/606
[#591]: https://github.com/munich-quantum-toolkit/ddsim/pull/591
[#571]: https://github.com/munich-quantum-toolkit/ddsim/pull/571
[#567]: https://github.com/munich-quantum-toolkit/ddsim/pull/567
[#556]: https://github.com/munich-quantum-toolkit/ddsim/pull/556
[#538]: https://github.com/munich-quantum-toolkit/ddsim/pull/538
[#407]: https://github.com/munich-quantum-toolkit/ddsim/pull/407
[#336]: https://github.com/munich-quantum-toolkit/ddsim/pull/336

<!-- Contributor -->

[**@burgholzer**]: https://github.com/burgholzer
[**@denialhaag**]: https://github.com/denialhaag
[**@DuenzingerClaudia**]: https://github.com/DuenzingerClaudia
[**@simon1hofmann**]: https://github.com/simon1hofmann

<!-- General links -->

[Keep a Changelog]: https://keepachangelog.com/en/1.1.0/
[Common Changelog]: https://common-changelog.org
[Semantic Versioning]: https://semver.org/spec/v2.0.0.html
[GitHub Release Notes]: https://github.com/munich-quantum-toolkit/ddsim/releases
[munich-quantum-toolkit]: https://github.com/munich-quantum-toolkit
[CMake presets]: https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html
[munich-quantum-toolkit/workflows]: https://github.com/munich-quantum-toolkit/workflows
