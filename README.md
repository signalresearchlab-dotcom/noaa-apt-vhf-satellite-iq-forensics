# NOAA APT (137 MHz) VHF Weather Satellite IQ Reverse-Engineering Engine

An end-to-end **17-Stage Signal Intelligence & Satellite Imagery Forensics Pipeline** in **Python & NumPy** that reverse-engineers real `192 kHz` VHF NOAA APT complex baseband captures: tracking `-19.52 Hz/s` LEO orbital Doppler drift, demodulating wideband FM (`70.95 kHz` 99% OBW) and the `2400.88 Hz` AM subcarrier via analytic Hilbert envelope recovery, locking **Dual Sync-A (`1040 Hz`) & Sync-B (`832 Hz`)** (`r = 0.9432`), and decommutating **Channel A (Visible)**, **Channel B (Thermal Infrared)**, and **Radiometric Telemetry Wedges**.

## Real-Capture NOAA APT Decommutation & Telemetry Dashboard
![NOAA APT Dashboard](results/noaa_apt_complete_decommutation_dashboard.png)

## Deep NOAA KLM Radiometric & Telemetry Wedge Forensics (`Minute-Marker & Brightness Temp`)
![Deep Radiometric Dashboard](results/noaa_apt_deep_radiometric_dashboard.png)

## Deep Radiometric Calibration & Orbital Geophysical Reconstruction
![Deep Radiometric Dashboard](results/noaa_apt_deep_radiometric_dashboard.png)
![Orbital Geophysical Dashboard](results/noaa_apt_orbital_geophysical_dashboard.png)

## Deep Radiometric Calibration & Orbital Geophysical Reconstruction
![Deep Radiometric Dashboard](results/noaa_apt_deep_radiometric_dashboard.png)
![Orbital Geophysical Dashboard](results/noaa_apt_orbital_geophysical_dashboard.png)

## Final Deskewed Line-by-Line & Cross-Sensor AVHRR Physics Ledger
![Final Line-by-Line Dashboard](results/noaa_apt_final_line_by_line_dashboard.png)

## Spacecraft Transmitter & Receiver Channel Hardware Forensics
![Spacecraft Hardware Forensics](results/noaa_apt_spacecraft_hardware_forensics.png)

---

## Author & License

- **Author:** Shahnawaz Khurram — Principal RF & DSP Engineer
- **Organization:** [Signal Research Lab](https://github.com/signalresearchlab-dotcom)
- **License:** MIT License (`Copyright (c) 2026 Shahnawaz Khurram — Signal Research Lab`)

## Consulting, Custom R&D & Collaboration

![Signal Research Lab — Consulting & Collaboration](https://raw.githubusercontent.com/signalresearchlab-dotcom/noaa-apt-vhf-satellite-iq-forensics/main/SIGNAL_RESEARCH_LAB_SERVICES.png)
