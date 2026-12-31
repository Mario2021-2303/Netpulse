from netpulse.models import ExternalProbe, LocalInventory
from netpulse.core.inventory import check_local_socket #importa funciones
from netpulse.core.probe import probe_tcp_target # importa funciones

def evaluate_target(host: str, port: int):
    local_info = check_local_socket(port)
    probe_info = probe_tcp_target(host, port)

    if local_info.is_listening and probe_info.reachable:
        state = "OPEN"

    elif local_info.is_listening and not probe_info.reachable:
        if local_info.bind_address == "127.0.0.1" or local_info.bind_address == "::1":
            state = "LOOPBACK_ONLY"
        else:
            state = "FIREWALLED"

    elif not local_info.is_listening and not probe_info.reachable:
        state = "CLOSED"

    elif not local_info.is_listening and probe_info.reachable:
        state = "REMOTE_ONLY"

    return { "host": host, 
            "port": port, 
            "state": state, 
            "local": local_info, 
            "probe": probe_info, }