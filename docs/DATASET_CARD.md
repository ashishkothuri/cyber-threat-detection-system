# Dataset card

## Purpose
The included `dataset.csv` is a small demonstration dataset for exercising the dashboard and model pipeline.

## Contents
- 50 hand-constructed rows.
- Network-like source and destination IP fields.
- Three model features: bytes, failed_logins and access_level.
- Binary label: 0 means normal; 1 means threat.

## Intended use
Local demonstrations, coursework and testing of the upload/inference workflow.

## Not intended for
Production security monitoring, benchmarking, claims about detection rates in real networks, or training a deployable intrusion detection model.

## Limitations
The dataset is small and patterned. Feature values and labels are illustrative rather than collected from a representative environment. A high score on a held-out split of this dataset does not establish generalisation to real traffic. Replace it with a properly governed, representative and independently labelled dataset before drawing operational conclusions.

## Privacy
The sample rows use private-address-style IP values and are not presented as real user traffic.
