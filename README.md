# TRACK_LINAC_LongWAKES_CSR

## Description

This notebook tracks an electron beam through KEKB linac from sectA to secC wire scanner  using **OCELOT**, including collective effects:

- Longitudinal wakefields  
- Coherent Synchrotron Radiation (CSR)  
- Wake + CSR combined  

It compares how these effects impact emittance.

---

## What It Does

- Generates a Gaussian particle bunch (100k particles) with 30 mm mrad norm emittance in x,y to simulate real measurements.
- Tracks it through the linac lattice
- Runs different cases:
  - No collective effects
  - Wake only
  - CSR only
  - Wake + CSR
- Computes final beam parameters (emittance, energy spread, phase space)

---

## Output

The notebook produces:

- Phase space plots  
- Beam projections  
- Emittance values  
- Final beam summary  

---

## Requirements

- OCELOT  
- NumPy  
- Matplotlib  
- Linac lattice file  
- Wake table file (if used)

---

This notebook is used to study how collective effects affect beam quality in a linac.
