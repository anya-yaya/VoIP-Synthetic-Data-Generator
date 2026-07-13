import random

PROTOCOLS = [

    {
        "signaling": "SIP",
        "media": "RTP",
        "encrypted": False
    },

    {
        "signaling": "SIP",
        "media": "SRTP",
        "encrypted": True
    },

    {
        "signaling": "SIP-TLS",
        "media": "SRTP",
        "encrypted": True
    }

]


def choose_protocol():

    return random.choice(PROTOCOLS)