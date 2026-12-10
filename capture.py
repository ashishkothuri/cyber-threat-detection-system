"""Optional, manual packet capture helper.

Packet capture may require administrator/root privileges and permission from
the network owner. This module is not started automatically by the dashboard.
"""


def capture_packets(packet_limit=20, interface=None, timeout=15):
    """Capture a bounded number of packets and return extracted metadata."""
    try:
        from scapy.all import sniff
    except ImportError as exc:
        raise RuntimeError("Scapy is not installed. Run pip install scapy.") from exc

    if packet_limit < 1 or timeout < 1:
        raise ValueError("packet_limit and timeout must be positive.")

    from utils import extract_features

    captured = []

    def handle_packet(packet):
        try:
            captured.append(extract_features(packet))
        except (ValueError, RuntimeError):
            return

    sniff(
        prn=handle_packet,
        count=packet_limit,
        iface=interface,
        timeout=timeout,
        store=False,
    )
    return captured


if __name__ == "__main__":
    print("Starting a short packet capture. Run with the required permissions and only on a network you are authorised to monitor.")
    rows = capture_packets()
    print(f"Captured {len(rows)} packets.")
    for row in rows:
        print(row)
