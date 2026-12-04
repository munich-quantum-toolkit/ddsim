# Copyright (c) 2023 - 2026 Chair for Design Automation, TUM
# Copyright (c) 2025 - 2026 Munich Quantum Software Company GmbH
# All rights reserved.
#
# SPDX-License-Identifier: MIT
#
# Licensed under the MIT License

"""A quantum circuit simulator based on decision diagrams powered by MQT Core."""

from mqt.core.mlir import build_functionality, sample, simulate
from mqt.core.plugins.qiskit import DDSIMBackend as SamplingSimulatorBackend

__all__ = ["SamplingSimulatorBackend", "build_functionality", "sample", "simulate"]
