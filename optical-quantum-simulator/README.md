# LCD Polarization Gate Emulator and Single-Qubit TDSE Numerical Solver

Experimental characterization of a salvaged Twisted-Nematic LCD panel repurposed as a programmable polarization modulator. It bridges physical two-level optical state control with numerical solutions to the one-qubit Time-Dependent Schrödinger Equation.

---

## Overview

In an earlier essay (`Numerical Integration of the Schrödinger Equation: Investigating the Effect of Method Order on the Accuracy of Qubit Time Evolution`), I solved the one-qubit Time-Dependent Schrödinger Equation under a time-independent Hamiltonian using **Forward Euler**, **RK2**, and **RK4**, comparing numerical truncation and norm errors against the analytic solution.

This project builds a physical version of a two-level quantum system using light polarization:

* Qubit states (|0>, |1>) match horizontal and vertical light polarizations (|H>, |V>). A 650 nm red laser goes through an input polarizer to start in |H>.
* The bare TN LCD acts like a rotation gate controlled by grayscale values (0 to 255) sent over HDMI from a Raspberry Pi 3B.
* An output polarizer and photodiode with an MCP3008 ADC measure the light intensity, which follows Malus's Law: T_norm = cos^2(theta).

---

## Prerequisites

* Raspberry Pi 3B with Raspberry Pi OS and SPI enabled
* Python 3
* Python packages: numpy, pandas, matplotlib, pygame, gpiozero, scipy

---

## Hardware

* 650 nm red laser on a mount
* Two linear polarizers (input polarizer and output analyzer)
* Bare Twisted-Nematic LCD panel and HDMI controller board
* Photodiode sensor module (analog AO pin connected to MCP3008 Channel 0)
* MCP3008 10-bit ADC wired to the Raspberry Pi 3B over SPI
* Raspberry Pi 3B and optical breadboard/mounts
