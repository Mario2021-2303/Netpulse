from dataclasses import dataclass, asdict
from enum import Enum
from typing import Optional
from datetime import datetime, timezone


class DiagnosticState(str, Enum):
    """Glosario estricto de estados sin solapamiento."""

    UNAVAILABLE = "unavailable"  # No escucha localmente ni responde externamente
    LOCAL_ONLY = "local-only"    # Escucha solo en loopback (127.0.0.1 / ::1)
    REACHABLE = "reachable"      # Escucha y es alcanzable en la red
    FILTERED = "filtered"        # Escucha pero la prueba externa dio timeout/descarte
    UNREACHABLE = "unreachable"  # Escucha pero la prueba externa dio rechazo explícito (RST/ICMP)


class Protocol(str, Enum):
    TCP = "TCP"
    UDP = "UDP"


class AddressFamily(str, Enum):
    IPV4 = "IPv4"
    IPV6 = "IPv6"


@dataclass
class Target:
    """Objetivo de la inspección."""

    address: str
    port: int
    protocol: Protocol = Protocol.TCP
    family: AddressFamily = AddressFamily.IPV4


@dataclass
class LocalInventory:
    """Plano 1: Inventario local del socket del host."""

    is_listening: bool
    bind_address: Optional[str] = None
    interface: Optional[str] = None
    process_pid: Optional[int] = None
    process_name: Optional[str] = None
    permission_denied: bool = False


@dataclass
class ExternalProbe:
    """Plano 2: Sondaje de conectividad externa."""

    executed: bool
    probe_type: str = "TCP_CONNECT"
    reachable: bool = False
    rtt_ms: Optional[float] = None
    error_code: Optional[str] = None


@dataclass
class DiagnosticResult:
    """Resultado consolidado del diagnóstico."""

    target: Target
    local_inventory: LocalInventory
    external_probe: ExternalProbe
    state: DiagnosticState
    reason: str
    timestamp: str = ""

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict:
        """Exporta la estructura a diccionario listo para serializar a JSON."""

        return asdict(self)
