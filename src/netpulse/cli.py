import argparse
from  netpulse.core.policy import evaluate_target

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 80


def resolve_target(target1: str, target2: str | None) -> tuple[str, int]:
    """Resolve the target host and port from user input."""

    if ":" in target1 and target2 is None:
        host, port = target1.split(":", 1)
        return host, int(port)

    if target1.isdigit() and target2 is None:
        return DEFAULT_HOST, int(target1)

    if target2 is not None:
        return target1, int(target2)

    return target1, DEFAULT_PORT


def main():
    parser = argparse.ArgumentParser(
        description="NetPulse: TCP port auditing and diagnostics."
    )

    parser.add_argument(
        "target1",
        type=str,
        help="Target IP, hostname, port, or IP:port (e.g. 127.0.0.1, 8080, 127.0.0.1:22)",
    )

    parser.add_argument(
        "target2",
        nargs="?",
        default=None,
        help="Optional TCP port when the target is provided separately",
    )

    args = parser.parse_args()

    host, port = resolve_target(args.target1, args.target2)

    result = evaluate_target(host, port)

    print("=" * 50)
    print(f" NETPULSE AUDIT REPORT: {result['host']}:{result['port']}")
    print("=" * 50)

    print(f"Network State: [ {result['state']} ]")

    print("-" * 50)
    print("[+] Local Inventory:")
    print(f" - Listening: {result['local'].is_listening}")
    print(f" - Bind Address: {result['local'].bind_address}")

    print("\n[+] External Probe:")
    print(f" - Reachable: {result['probe'].reachable}")
    print(f" - RTT (Latency): {result['probe'].rtt_ms:.2f} ms")

    print("=" * 50)


if __name__ == "__main__":
    main()