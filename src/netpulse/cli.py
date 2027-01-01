import argparse
from  netpulse.core.policy import evaluate_target

def main():
 parser = argparse.ArgumentParser( description="NetPulse: PORT AND HOST SEEKER" )

 parser.add_argument(
    "host",
    type=str,
    help="IP addres or Target (ex. 127.0.0.1)"
)

 parser.add_argument(
    "port",
    type=int,
    help="Port number or Target (ex. 22, 80)"
)

 
 

 args = parser.parse_args()
 result = evaluate_target(args.host, args.port)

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

 
pass

if __name__ == "__main__": 
   main()