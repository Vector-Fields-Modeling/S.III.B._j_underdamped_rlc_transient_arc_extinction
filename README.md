# Underdamped RLC Transient & Arc Extinction — Multi-Scale Analysis (Scales 2–4)

This component implements the analytical modeling of the **underdamped RLC circuit discharge and arc extinction dynamics** across temporal **Scales 2 through 4** ($0 - 3.0\ \mu\text{s}$) following quantum breakdown in ultra-high vacuum (UHV). It resolves the oscillatory inter-electrode potential $V_{\text{sub}}(t)$ driven by a $50\ \text{kV}$ capacitive source ($R = 10\ \Omega$, $L = 2\ \mu\text{H}$, $C = 100\ \text{pF}$, characteristic impedance $Z_0 = 141.42\ \Omega$).

## 📊 Visual Output

The script renders a comprehensive transient waveform figure spanning $0$ to $3.0\ \mu\text{s}$ with annotated regime milestones:

* **Oscillatory Voltage & Decay Envelope:** Plots the $11.25\ \text{MHz}$ damped sinusoidal voltage $V_{\text{sub}}(t)$ bounded by the exponential decay envelope $\pm V_0 e^{-\alpha t}$ ($\tau_{\text{env}} = 0.4\ \mu\text{s}$).
* **Scale 2 — RLC Current Peak:** Marks the first current surge peak at $t_p = 21.73\ \text{ns}$ reaching $I_{\text{peak}} = 334.9\ \text{A}$.
* **Scale 3 — Anodic Ion Impact:** Evaluates the instantaneous inter-electrode potential ($V = -6.16\ \text{kV}$) at the ballistic tungsten ion impact time $t = 383\ \text{ns}$.
* **Scale 4 — Confinement & Arc Extinction:** Identifies the $5\tau_{\text{env}}$ plasma confinement threshold at $t = 2.0\ \mu\text{s}$ ($\pm 336.9\ \text{V}$) and full arc extinction at $t = 3.0\ \mu\text{s}$ where $|V_{\text{env}}| = 27.65\ \text{V} < 28\ \text{V}$.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes damping factor $\alpha = R/(2L) = 2.5 \times 10^6\ \text{s}^{-1}$, damped natural frequency $\omega_d = \sqrt{(LC)^{-1} - \alpha^2} = 7.0666 \times 10^7\ \text{rad/s}$, and exact analytical voltage response $V_{\text{sub}}(t) = V_0 e^{-\alpha t}\left[\cos(\omega_d t) + (\alpha/\omega_d)\sin(\omega_d t)\right]$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Evaluates 3,000 high-resolution temporal points across the $3.0\ \mu\text{s}$ window, prints key Scale 2–4 metrics to the console, and generates a 300 DPI annotated plot.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python underdamped_rlc_transient_arc_extinction.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
