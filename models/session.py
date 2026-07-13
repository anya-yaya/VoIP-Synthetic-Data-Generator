from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Session:

    session_id: str

    caller_id: str

    callee_id: str

    caller_ip: str

    callee_ip: str

    start_time: Optional[float] = None

    end_time: Optional[float] = None

    duration: float = 0.0

    state: str = "CREATED"

    call_outcome: Optional[str] = None

    signaling_protocol: Optional[str] = None

    media_protocol: Optional[str] = None
   
    encrypted: bool = False

    codec: Optional[str] = None

    signaling_available: bool = False

    packetization_interval: int = 0

    payload_type: int = 0

    payload_size: int = 0

    bitrate: int = 0

    bandwidth_requirement: str = ""

    packet_count: int = 0

    wav_reference: Optional[str] = None

    # Comfort Noise (RFC 3389)

    comfort_noise: bool = False

    comfort_noise_packets: int = 0

    voice_activity_detection: bool = False