# AstrophysicsLaboratory

This repository contains code for the **Astrophysics Lab** course project, focused on observing and analyzing the planetary nebula **M27 (Dumbbell Nebula)** at the CIGeoE Astronomical Observatory in Lisbon.

## Collaborators
This project was completed in collaboration with:  
- Maria Colaço  
- Hector Cabo

## Project Objectives

- Understand the properties and chemical composition of a nebula  
- Measure luminosity profiles and integrated luminosity  
- Obtain color-composite images from CCD observations  
- Write a scientific report summarizing observations, methods, and results

## Current Files Overview

- **Scripts / Analysis**
  - `align.py` – Align CCD images for stacking
  - `calib.py` – Calibration routines for raw images
  - `aperture_r.py`, `aperture_g.py`, `aperture_b.py` – Aperture photometry for red, green, and blue filters
  - `photometry.py` – Photometric analysis and flux measurements
  - `gaia.py` – Cross-match star catalog utilities
  - `rgb.py` – Combine processed images into a color-composite

- **Figures**
  - `calib_blue_1.png`, `calib_blue_2.png`, `calib_green_1.png`, `calib_green_2.png` – Example calibration images
  - `M27 Not Clean.jpeg` – Example raw or preliminary image

> ⚠️ **Note:** The raw observation data could not be included in the repository.
