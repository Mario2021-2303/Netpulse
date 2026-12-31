import socket, time
from netpulse.models import LocalInventory
from netpulse.models import ExternalProbe
def probe_tcp_target(host: str, port: int, timeout: float = 2.0) -> ExternalProbe:
    """
    Comprueba la conectividad TCP hacia un host y puerto determinados.
    """
    # La varible sock almacena el socket, esta variable guarda dentro de si
    # funciones relativas al protocolo IP en este caso si esta transmitiendo algun dato
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    start_time = time.perf_counter()
    try:
        result_code = sock.connect_ex((host, port))
        end_time = time.perf_counter()
        rtt_ms = (end_time - start_time) * 1000
        if result_code == 0:
            return ExternalProbe(executed=True, reachable=True, rtt_ms=rtt_ms, error_code=str(None))
        
        return ExternalProbe(executed=True, reachable=False, rtt_ms=rtt_ms, error_code=str(result_code))
            
    finally: 
        sock.close()  
    
pass