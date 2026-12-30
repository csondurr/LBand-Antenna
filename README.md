# FREKDAL — Open-Source L-Band (1.52–1.71 GHz) Ultra-Low-Profile AMC RHCP Satellite Antenna

<p align="center">
  <img src="FREKDAL%20anten%20prototipi_%20mikrodalga%20laboratuvar%C4%B1.png" alt="FREKDAL L-Band AMC RHCP Antenna Prototype" width="850"/>
</p>

<p align="center">
  <strong>Zero PEC • 100% Real Lossy FR-4 • Real 1 oz Annealed Copper • 4 Standard 2-Layer PCBs • 9.99 dBic Core / 8.66 dBic System Peak Gain</strong>
</p>

---

## 1. Project Overview & Target Satellite Services

**FREKDAL** is a fully open-source, ultra-low-profile ($18.0\text{ mm} \approx \lambda_0 / 10.3$), high-efficiency **Right-Hand Circularly Polarized (RHCP)** planar satellite antenna engineered specifically to be fabricated on **standard, low-cost 2-layer FR-4 PCBs** (JLCPCB / PCBWay) without resorting to expensive Rogers/PTFE substrates.

It covers the entire primary L-band amateur and commercial satellite downlink spectrum in a single compact $168 \times 168 \times 18.0\text{ mm}$ form factor:

| Target Service | Frequency Band (MHz) | Polarization | Primary Application |
| :--- | :---: | :---: | :--- |
| **Inmarsat (AERO / STD-C / EGC)** | $1525\text{–}1559$ | RHCP | Aviation ACARS, maritime safety, L-band SDR |
| **GPS L1 / Galileo E1** | $1575.42$ | RHCP | High-gain GNSS reception & timing |
| **Iridium (Downlink)** | $1616\text{–}1626.5$ | RHCP | LEO satellite voice/data/pager decoding |
| **NOAA HRPT / Meteor-M / MetOp** | $1698\text{–}1710$ | RHCP | High-resolution weather satellite imagery |

---

## 2. First-Principles Electromagnetic Architecture (Why This Design Works on FR-4)

### 2.1 Overcoming the "Solid FR-4 AMC Trap"
A conventional Artificial Magnetic Conductor (AMC) printed on a solid $1.6\text{ mm}$ FR-4 substrate ($\varepsilon_r = 4.35, \tan\delta = 0.022$) fails at L-band for two fundamental physical reasons:
1. **Narrow Phase Bandwidth:** The $\pm 90^\circ$ in-phase reflection bandwidth scales as $\text{FBW}_{\pm 90^\circ} \approx \frac{2\pi h}{\lambda_0} \approx 5.4\%$ ($\sim 87\text{ MHz}$), less than half the required $11.8\%$ ($190\text{ MHz}$).
2. **Severe Dielectric Absorption:** At AMC resonance, high electric field concentration inside lossy FR-4 yields $|\Gamma(f_0)| \approx -6.0\text{ dB}$ — **~75% of incident power is converted into heat**.

### 2.2 The FREKDAL Solution: Air-Cavity $6\times 6$ AMC + Shallow Copper-Lined Cavity + Symmetric Crossed Bowtie
1. **Air-Cavity Via-Less $6\times 6$ AMC Metasurface:** By suspending a thin $0.8\text{ mm}$ FR-4 Frequency Selective Surface (FSS) **$9.0\text{ mm}$ above the ground plane** using M3 Nylon (PA66) standoffs, $>90\%$ of the stored magnetic energy resides in air. This expands the $\pm 90^\circ$ reflection phase bandwidth to **$>32\%$ ($527\text{ MHz}$)** and reduces FR-4 reflection loss to only **$-0.64\text{ dB}$**.
2. **Shallow Copper-Lined FR-4 Cavity ($168 \times 168 \times 18.0\text{ mm}$):** Four standard $0.8\text{ mm}$ FR-4 perimeter wall strips lined with 1 oz copper and stitched with $8\text{ mm}$ ($<\lambda_0/20$) vias suppress edge diffraction and back-lobe radiation, pushing the **Front-to-Back (F/B) ratio above $21\text{ dB}$** and lifting aperture efficiency close to the theoretical uniform limit $D_{\max} = \frac{4\pi A}{\lambda_0^2}$.
3. **Symmetric Orthogonal Crossed Bowtie Radiator:** Placed $6.8\text{ mm}$ above the AMC on $0.8\text{ mm}$ FR-4 ($X$-dipole on `F.Cu`, $Y$-dipole on `B.Cu`), fed in quadrature ($0^\circ / -90^\circ$) via a dedicated low-loss SMD feed network on the underside of the ground PCB (**TTM/Anaren X3C14F1-03S** $90^\circ$ hybrid + **2× Johanson 1720BL15B0050** 1:1 baluns).

---

## 3. Full-Wave EM Simulation Methodology (CST Studio Suite 2025)

Every simulation in this repository strictly obeys **Zero-PEC real-world modeling**:
* **Conductors:** `Copper_Annealed` (`Lossy metal`, $\sigma = 5.8\times 10^7\text{ S/m}$, skin depth $\delta_s = 1.64\ \mu\text{m}$ @ $1.615\text{ GHz}$). **0 PEC used anywhere.**
* **Dielectric Substrate:** `FR4_Lossy` ($\varepsilon_r = 4.35, \tan\delta = 0.022$ nominal; corner-tested across $\varepsilon_r \in [4.20, 4.60]$ and $\tan\delta \in [0.020, 0.025]$).
* **Mechanical Hardware Included in 3D EM:** All 8 M3 Nylon PA66 standoffs ($\varepsilon_r = 3.2, \tan\delta = 0.02$) at $\pm 76.5\text{ mm}$ (bottom) and $\pm 38.0\text{ mm}$ (top) + FR-4 cavity walls.
* **Energy Conservation (Power Balance):** Verified via `cst_check_power_balance` (`expanded open` boundaries, $-40\text{ dB}$ steady-state limit, 1D power-loss monitors enabled):
  $$\frac{P_{\text{acc}} - P_{\text{rad}} - P_{\text{loss,diel}} - P_{\text{loss,metal}}}{P_{\text{acc}}} \in [-0.08\%, +0.07\%] \quad (\mathbf{>99.92\%\text{ closed}})$$

---

## 4. Complete Simulation & Co-Simulation Results

### 4.1 Stage 1 — AMC Unit Cell Characterization (`LBand_AMC_UnitCell.cst`)
* **Unit Cell Geometry:** Period $p = 26.5\text{ mm}$, square patch $w = 25.44\text{ mm}$ ($g = 1.06\text{ mm}$), $h_{\text{air}} = 9.0\text{ mm}$, $h_{\text{sub}} = 0.6\text{–}0.8\text{ mm}$ FR-4.
* **$0^\circ$ Reflection Phase Resonance:** **$1.626\text{ GHz}$**
* **$\pm 90^\circ$ In-Phase Bandwidth:** **$1.385\text{–}1.912\text{ GHz}$ ($527\text{ MHz}$, $32.4\%$ FBW)**
* **Phase Across Target Band ($1.52\text{–}1.71\text{ GHz}$):** $+44^\circ$ to $-34^\circ$
* **Reflection Loss $|\Gamma|$ (Lossy FR-4 + Real Cu):** $-0.64\text{ dB}$ peak at resonance ($86.3\%$–$89.5\%$ reflection efficiency)

### 4.2 Stage 2 — Gerber-Synced Real 1 oz ($0.035\text{ mm}$) Copper Verification (`LBand_FINAL_SOTA_SYNC_35um.cst`)
Includes exact $0.035\text{ mm}$ copper thickness, $\pm 76.5\text{ mm}$ bottom Nylon standoffs, and $\pm 38.0\text{ mm}$ top Radiator Nylon standoffs:

<p align="center">
  <img src="Plots/fig1_s11_s22.png" alt="S11 and S22 Return Loss vs Frequency" width="820"/>
</p>

<p align="center">
  <img src="Plots/fig2_gain_ar.png" alt="RHCP Gain and Axial Ratio vs Frequency" width="820"/>
</p>

<p align="center">
  <img src="Plots/fig3_3d_radiation_pattern.png" alt="3D RHCP Radiation Pattern at 1.615 GHz" width="760"/>
</p>

| Frequency (GHz) | Target Service | $S_{11}$ / $S_{22}$ (dB) | Core RHCP Gain (dBic) | Core Axial Ratio (dB) | XPD (dB) | F/B Ratio (dB) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **1.520** | Inmarsat | **-13.13 / -11.47** | **8.92** | **0.14** | **42.12** | **22.63** |
| **1.575** | GPS L1 | **-15.73 / -12.59** | **9.25** | **0.27** | **36.30** | **22.26** |
| **1.615** | Iridium | **-20.82 / -14.65** | **9.54** | **0.43** | **32.06** | **21.95** |
| **1.660** | Mid-Band | **-23.41 / -19.58** | **9.84** | **0.66** | **28.37** | **21.51** |
| **1.710** | NOAA HRPT | **-12.46 / -19.66** | **9.99** | **0.93** | **25.39** | **20.82** |

### 4.3 Stage 3 — FR-4 Manufacturing Tolerance Corners (`NOM` / `LOW` / `HIGH`)
Verified across typical PCB fab batch variations ($\varepsilon_r \in [4.20, 4.60]$, $\tan\delta \in [0.020, 0.025]$):

| Freq (GHz) | **NOM** ($\varepsilon_r=4.35, \tan\delta=0.022$)<br>$S_{11}$ / RHCP / AR / $\eta_{\text{rad}}$ | **LOW** ($\varepsilon_r=4.20, \tan\delta=0.020$)<br>$S_{11}$ / RHCP / AR / F-B | **HIGH (Worst-Case)** ($\varepsilon_r=4.60, \tan\delta=0.025$)<br>$S_{11}$ / RHCP / AR / F-B |
| :---: | :---: | :---: | :---: |
| **1.520** | -11.6 dB / 8.87 dBic / 0.03 dB / **94.2%** | -11.3 dB / 8.88 dBic / 0.02 dB / 23.3 dB | -12.1 dB / 8.86 dBic / 0.04 dB / 23.4 dB |
| **1.575** | -13.5 dB / 9.21 dBic / 0.08 dB / **93.5%** | -13.0 dB / 9.22 dBic / 0.07 dB / 22.9 dB | -14.4 dB / 9.20 dBic / 0.11 dB / 22.9 dB |
| **1.615** | -16.6 dB / 9.51 dBic / 0.15 dB / **93.1%** | -15.7 dB / 9.52 dBic / 0.13 dB / 22.6 dB | -17.5 dB / 9.49 dBic / 0.19 dB / 22.5 dB |
| **1.660** | -21.0 dB / 9.82 dBic / 0.26 dB / **92.2%** | -21.4 dB / 9.85 dBic / 0.23 dB / 22.1 dB | -18.3 dB / 9.75 dBic / 0.31 dB / 22.0 dB |
| **1.710** | -14.2 dB / 9.99 dBic / 0.42 dB / **90.6%** | -16.1 dB / 10.08 dBic / 0.39 dB / 21.3 dB | -11.7 dB / 9.81 dBic / 0.49 dB / 21.1 dB |

### 4.4 Stage 4 — Full System RF Cascade Co-Simulation (Single SMA Input + Real Feed Losses)
Cascading the verified CST $0.035\text{ mm}$ 2-port antenna with realistic datasheet feed losses (**FR-4 $50\ \Omega$ microstrip `0.48 dB`** + **TTM/Anaren `X3C14F1-03S` `0.25 dB`** + **Johanson `1720BL15B0050` `0.60 dB`** = **`1.33 dB` total feed loss**) and worst-case combined imbalance (**`±0.60 dB` amplitude, `±4.5°` phase**):

| Frequency (GHz) | Co-Sim SMA $S_{11}$* | Core CST RHCP | **Full-System RHCP Gain** | **Full-System AR (Worst-Case)** |
| :---: | :---: | :---: | :---: | :---: |
| **1.520** | -33.7 dB | 8.92 dBic | **7.59 dBic** | **0.92 dB** |
| **1.575** | -31.5 dB | 9.25 dBic | **7.92 dBic** | **0.95 dB** |
| **1.615** | -29.1 dB | 9.54 dBic | **8.21 dBic** | **1.01 dB** |
| **1.660** | -26.5 dB | 9.84 dBic | **8.51 dBic** | **1.12 dB** |
| **1.710** | -24.5 dB | 9.99 dBic | **8.66 dBic** | **1.30 dB** |

*\*Note: In physical hardware, SMA connector VSWR limits measured input return loss to approximately `-18` to `-22 dB`, and realistic port-to-port isolation with vertical differential feeds will be `-22` to `-30 dB` (not the ideal symmetric `-121 dB`).*

---

## 5. PCB Fabrication Specifications (JLCPCB / PCBWay Ready)

All 4 boards are **standard 2-layer FR-4, 1 oz copper**, verified with automated DRC and multi-round Red Team audits (zero shorts, minimum clearance $\ge 0.26\text{ mm}$, exact $0.00\text{ mm}$ phase-length matching, silkscreen: `FREKDAL` only).

| Gerber ZIP (`Gerbers/`) | Dimensions | Thickness | Qty | Description |
| :--- | :---: | :---: | :---: | :--- |
| `01_Bottom_Feed_PCB_JLCPCB.zip` | $168.0 \times 168.0\text{ mm}$ | **1.0 mm** FR-4 | **1** | `F.Cu` full ground plane + solder frame; `B.Cu` X3C14F1-03S + 2× 1720BL15B0050 + 0805 50 Ω + SMA |
| `02_AMC_Metasurface_PCB_JLCPCB.zip` | $164.0 \times 164.0\text{ mm}$ | **0.8 mm** FR-4 | **1** | $6\times 6$ AMC square patches ($25.44\text{ mm}$, $p=26.5\text{ mm}$), $\pm 76.5\text{ mm}$ & $\pm 38.0\text{ mm}$ M3 holes |
| `03_Radiator_PCB_JLCPCB.zip` | $88.4 \times 88.4\text{ mm}$ | **0.8 mm** FR-4 | **1** | Symmetric $X$-bowtie (`F.Cu`) & $Y$-bowtie (`B.Cu`), 2× $0.9\text{ mm}$ PTH feed vias, $\pm 38.0\text{ mm}$ M3 holes |
| `04_Cavity_Wall_PCB_JLCPCB.zip` | $168.0 \times 18.0\text{ mm}$ | **0.8 mm** FR-4 | **4** | Copper-lined perimeter walls with $8\text{ mm}$ ($<\lambda_0/20$) stitching vias & exposed solder edge |

Vector fabrication drawings for all 4 boards (including a 4× zoom-in of the RF feed network) are available in [`Gerbers/FREKDAL_All_PCBs_Gerber_Drawings.pdf`](Gerbers/FREKDAL_All_PCBs_Gerber_Drawings.pdf).

---

## 6. Bill of Materials (BOM)

| Qty | Component / Part Number | Specification | Notes |
| :---: | :--- | :--- | :--- |
| 1 | **TTM / Anaren `X3C14F1-03S`** | 3 dB $90^\circ$ Hybrid Coupler, $1.2\text{–}1.7\text{ GHz}$ | $5.08 \times 3.18\text{ mm}$ (`0.200"×0.125"`), $<0.25\text{ dB}$ IL |
| 2 | **Johanson `1720BL15B0050`** | 1:1 RF Balun, $1.50\text{–}1.95\text{ GHz}$ | 0805 6-pin SMD; Left = $0^\circ$, Right = $180^\circ$ rotated |
| 1 | **50 Ω 1% 0805 SMD Resistor** | e.g., Vishay `CRCW080549R9FKEA` | Hybrid isolation termination |
| 1 | **Vertical 4-Pin SMA Female** | $50\ \Omega$, $2.54\text{ mm}$ pin pitch | e.g., Amphenol `132134` |
| 4 | **M3 × 9.0 mm Nylon (PA66) Standoff** | Non-metallic (NO metal screws!) | Bottom PCB $\leftrightarrow$ AMC PCB ($\pm 76.5\text{ mm}$) |
| 4 | **M3 × 6.8 mm Nylon (PA66) Standoff** | Non-metallic (NO metal screws!) | AMC PCB $\leftrightarrow$ Radiator PCB ($\pm 38.0\text{ mm}$) |
| 16 | **M3 Nylon (PA66) Screws & Nuts** | Non-metallic | Mounting all 3 horizontal PCBs |
| 4 | **22–25 mm Insulated Copper Wire** | $0.5\text{–}0.6\text{ mm}$ PTFE/enamel (2 twisted pairs) | Vertical differential feeds (`~17.6 mm` to `B.Cu`, `~18.4 mm` to `F.Cu`) |

---

## 7. Assembly & RHCP Polarity Lock

> **CRITICAL — RHCP Polarity Lock:** Because the right balun is physically rotated $180^\circ$ relative to the left balun, follow the exact differential wire mapping below to guarantee **IEEE Std 145 RHCP** (swapping one pair inverts polarization to LHCP):

| Channel | Bottom Feed Hole (`01_Bottom_Feed_PCB`) | Balun Pin (`B.Cu` View) | Radiator Destination (`03_Radiator_PCB`) |
| :--- | :---: | :---: | :--- |
| **X-Dipole ($0^\circ$)** | `(-2.5, -1.2)` | Pin 4 (`Bal-`) | **`+X` arm** (`F.Cu`, via `(+2.0, 0)` PTH hole) |
| **X-Dipole ($0^\circ$)** | `(-2.5, +1.2)` | Pin 3 (`Bal+`) | **`-X` arm** (`F.Cu`, via `(-2.0, 0)` PTH hole) |
| **Y-Dipole ($-90^\circ$)** | `(+2.5, +1.2)` | Pin 4 (`Bal-`) | **`+Y` arm** (`B.Cu` pad) |
| **Y-Dipole ($-90^\circ$)** | `(+2.5, -1.2)` | Pin 3 (`Bal+`) | **`-Y` arm** (`B.Cu` pad) |

Detailed step-by-step assembly and **VNA + Spinning-Linear Axial Ratio measurement procedures** are documented in [`FREKDAL_BOM_Montaj_ve_VNA_Test.txt`](FREKDAL_BOM_Montaj_ve_VNA_Test.txt).

---

## 8. Repository Structure

```text
LBand-Antenna/
├── README.md
├── FREKDAL anten prototipi_ mikrodalga laboratuvarı.png
├── FREKDAL_BOM_Montaj_ve_VNA_Test.txt
├── CST_Models/
│   ├── LBand_AMC_UnitCell.cst          # Verified AMC unit cell (f0 = 1.626 GHz, 32.4% FBW)
│   ├── LBand_FINAL_SOTA_SYNC_35um.cst  # Gerber-synced 0.035 mm (1 oz) Cu full-wave model + results
│   ├── LBand_FINAL_SOTA_NOM.cst        # Nominal FR-4 (eps_r=4.35, tan_d=0.022) + results
│   ├── LBand_FINAL_SOTA_LOW.cst        # Low-eps FR-4 corner (eps_r=4.20, tan_d=0.020) + results
│   └── LBand_FINAL_SOTA_HIGH.cst       # Worst-case FR-4 corner (eps_r=4.60, tan_d=0.025) + results
├── Gerbers/
│   ├── FREKDAL_All_PCBs_Gerber_Drawings.pdf
│   ├── 01_Bottom_Feed_PCB_JLCPCB.zip
│   ├── 02_AMC_Metasurface_PCB_JLCPCB.zip
│   ├── 03_Radiator_PCB_JLCPCB.zip
│   └── 04_Cavity_Wall_PCB_JLCPCB.zip
└── Scripts/
    ├── build_final_sota.py             # Reproducible CST Studio Python builder
    └── extract_quad_report.py          # IEEE Std 145 RHCP/LHCP/AR/XPD/F-B extractor
```

---

## 9. License

Released as **Open-Source Hardware** (CERN-OHL-P v2 / MIT). Build it, measure it, improve it, and share your L-band satellite captures!
