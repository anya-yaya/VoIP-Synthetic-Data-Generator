from dataclasses import dataclass

@dataclass
class Device:

    device_id: str

    ip_address: str

    device_type: str

    codec_support: list