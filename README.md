# Portable AOI Prototype – AOI After Wave Solder

## Overview

This project demonstrates a **portable Automated Optical Inspection (AOI) concept focused on detecting defects after the wave solder process**.

Traditional AOI systems often rely heavily on SMT placement data and predicted outcomes. However, defects introduced during **wave soldering** require direct inspection of the actual solder joints.

This prototype explores a **visual inspection approach that analyzes the board image after wave solder** to identify potential solder defects.

---

## Objective

The goal is to demonstrate a simple and portable inspection tool that can:

* Detect **solder defects after wave soldering**
* Highlight **thin solder bridges**
* Provide **defect counting**
* Allow **inspection filtering** for specific defect types

---

## Current Prototype Features

### Version 1

* Basic defect detection using image comparison

### Version 2

* Defect highlighting
* Zoom view for inspection areas

### Version 3

* Inspection mode selection
* Whole board scan or **Thin solder bridge detection**
* Red box highlighting for thin bridges
* Interactive **zoom when clicking a detected defect**

---

## Inspection Concept

The inspection workflow focuses on the **actual solder result** rather than predicted outcomes.

Process flow:

SMT → Wave Solder → AOI After Wave

The AOI system analyzes the **post-wave solder image** to detect anomalies such as:

* Thin solder bridges
* Irregular solder patterns
* Potential shorting risks

---

## Future Development

Future improvements may include:

* Integration with **board serial number tracking**
* Capturing images at **SMT stage and Wave stage** for traceability
* Comparing images through the manufacturing process
* Linking inspection with **BOM and schematic information**
* Reducing false failures by focusing on **true solder defects**

---

## Repository Contents

```
detect_solder_defects.py
detect_solder_defects_v2.py
detect_solder_defects_v3.py
golden_bottom.jpg
test_bottom.jpg
```

---

## Purpose

This project is intended as a **concept prototype** to explore how portable inspection tools can support **wave solder quality control and defect analysis**.

The focus is on practical inspection of the **actual solder condition**, helping engineers identify defects that may not be predicted earlier in the process.
