from dataclasses import dataclass

@dataclass
class User:

    user_id: str

    ip_address: str

    state: str = "OFFLINE"

    device: str = "Softphone"