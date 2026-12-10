"""Utilities for extracting simple metadata from Scapy packets.

Scapy is optional. Import this module without Scapy installed for the dashboard;
install requirements.txt before using live packet capture.
"""


def extract_features(packet):
    """Extract packet length, transport protocol code and source port."""
    try:
        from scapy.layers.inet import TCP, UDP
    except ImportError as exc:
        raise RuntimeError("Scapy is required for packet feature extraction. Install it with pip install scapy.") from exc

    length = len(packet)
    if packet.haslayer(TCP):
        protocol = 1
        source_port = int(packet[TCP].sport)
    elif packet.haslayer(UDP):
        protocol = 2
        source_port = int(packet[UDP].sport)
    else:
        protocol = 0
        source_port = 0
    return {"length": length, "protocol": protocol, "source_port": source_port}
