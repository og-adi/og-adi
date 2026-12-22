<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
    <img alt="Aditya Gupta — Digital VLSI, Embedded Firmware, Lab Instrumentation" src="./assets/header-dark.svg" width="100%" />
  </picture>
</p>

I build hardware-adjacent systems from **RTL and synthesis** through **embedded firmware** and **measurement automation** — with reproducible verification, real lab captures, and transparent engineering trade-offs documented in every repository.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/metrics-light.svg" />
    <img alt="Verified Engineering Highlights" src="./assets/metrics-dark.svg" width="100%" />
  </picture>
</p>

---

### Selected Engineering Projects

| Project | Domain | Stack | Verified Impact & Highlights |
| :--- | :--- | :--- | :--- |
| **[kmeans_hardware_accelerator](https://github.com/og-adi/kmeans_hardware_accelerator)** | Digital VLSI / ASIC | SystemVerilog · Yosys · OpenROAD · OpenSTA · Sky130HD · Python | Parameterized Lloyd's K-Means core (`K=16`, `DIM=32`, Q8.8 fixed-point, `MAX_POINTS=4096`). **1.0000** fixed-vs-float agreement; **`0 / 512`** centroid & label mismatches in ModelSim/Questa and Icarus Verilog (`16/16` cluster coverage). Synthesized to **293,969 cells (~2.25 mm²)** on Sky130HD; placement-stage timing closed at **10.5 ns (~95.2 MHz)** with **+0.49 ns setup / +0.20 ns hold** and `0.00 ns` TNS (CTS/route pending). |
| **[moku-photonics-lab](https://github.com/og-adi/moku-photonics-lab)** | Lab Instrumentation / DAQ | Python · Moku:Go · Tkinter · Matplotlib · pytest | Serial **1f (8 kHz) / 2f (16 kHz)** Lock-In harmonic acquisition suite for Liquid Instruments Moku:Go. Includes auto peak-based trigger calibration, 1024-sample frame validation, rolling averages, per-stage timing telemetry, offline `pytest` suite, and sweep benchmarks reaching **0.5994 cyc/s** (`1.67 s/cycle` @ 100 Hz ramp, 800 Hz LPF). |
| **[matsya](https://github.com/og-adi/matsya)** | Embedded Firmware | C · STM32F446RE · HAL · DMA · ADC/DAC · I²C | Adaptive sonar-style pulse generator driving a **12-bit DAC via circular DMA at 1 MHz** (LFM chirp, geometric sweep, Barker-7 phase-coded pulse), dual-channel ADC response mapping, and a dependency-free **SSD1306 OLED** driver. Hardware-agnostic `waveform_gen.c` verified with host-side GCC tests alongside oscilloscope and spectrum-analyzer captures. |
| **[cogniband](https://github.com/og-adi/cogniband)** | Edge Systems / IoT | Python · Flask-SocketIO · OpenCV · dlib · SQLite · Telegram API | Assistive wearable & monitoring platform for Alzheimer's care running on Raspberry Pi. Integrates live video streaming, face recognition, GPS geofencing with SOS alerts, bilingual English/Hindi TTS feedback, a Leaflet.js web dashboard, and remote caregiver control via Telegram bot. |
| **[asic_design_flow](https://github.com/og-adi/asic_design_flow)** | ASIC / Synthesis Labs | Verilog · Tcl · Yosys · Covered | Structured RTL design-flow exercises covering simulation scripting, code coverage analysis, and open-source synthesis workflows. |

---

### Technical Skills

| Area | Tools, Languages & Platforms |
| :--- | :--- |
| **Digital VLSI & RTL** | `SystemVerilog` · `Verilog` · `Yosys` · `OpenROAD` · `OpenSTA` · `ModelSim / Questa` · `Icarus Verilog` · `GTKWave` · `Sky130HD` · `Tcl` |
| **Embedded & Hardware** | `C` · `C++` · `STM32F446RE (HAL / CubeIDE)` · `ESP32` · `Raspberry Pi` · `DMA` · `ADC / DAC` · `I²C` · `UART` · `Basys3 (Artix-7)` |
| **Instrumentation & Verification** | `Python` · `Liquid Instruments Moku:Go` · `pytest` · `Matplotlib` · `Tkinter` · Fixed-Point Golden Models · Oscilloscope & Spectrum Validation |
| **Edge, Web & Systems** | `OpenCV` · `face-recognition (dlib)` · `Flask` · `Flask-SocketIO` · `SQLite` · `Leaflet.js` · `Telegram Bot API` · `Git` · `Linux / WSL` |

---

### Recognition & Additional Work

- **Autonomous Micromouse ([fork / team repo](https://github.com/og-adi/Micromouse))** — Winner at **IIT BHU Technex'25** and **IIIT Nagpur TantraFiesta'25** (`ESP32`, `VL53L0X` ToF array via `TCA9548A`, FloodFill navigation, dual PID wall-following & trapezoidal velocity profiling).
- **Control Basics ([PID-controller](https://github.com/og-adi/PID-controller))** — Lightweight Python PID algorithm implementation for line-following robots.

---

<p align="center">
  <a href="https://github.com/og-adi?tab=repositories"><img src="https://img.shields.io/badge/GitHub-All_Repositories-181717?style=flat-square&logo=github&logoColor=white" alt="All Repositories" /></a>
  <img src="https://img.shields.io/badge/Focus-VLSI_%7C_Embedded_%7C_Instrumentation-0969DA?style=flat-square" alt="Focus Areas" />
</p>
