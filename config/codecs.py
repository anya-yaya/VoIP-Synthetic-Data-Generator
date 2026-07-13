CODECS = {

    "G.711 PCMU": {
        "bitrate": 64000,
        "payload_type": 0,
        "packetization": 20,
        "payload_size": 160,
        "bandwidth": "High"
    },

    "G.711 PCMA": {
        "bitrate": 64000,
        "payload_type": 8,
        "packetization": 20,
        "payload_size": 160,
        "bandwidth": "High"
    },

    "G.729": {
        "bitrate": 8000,
        "payload_type": 18,
        "packetization": 20,
        "payload_size": 20,
        "bandwidth": "Low"
    },

    "G.722": {
        "bitrate": 64000,
        "payload_type": 9,
        "packetization": 20,
        "payload_size": 160,
        "bandwidth": "Medium"
    },

    "G.723.1": {
        "bitrate": 6300,
        "payload_type": 4,
        "packetization": 30,
        "payload_size": 24,
        "bandwidth": "Very Low"
    },

    "Opus": {
        "bitrate": 32000,
        "payload_type": 111,
        "packetization": 20,
        "payload_size": 80,
        "bandwidth": "Adaptive"
    },

    "SILK": {
        "bitrate": 24000,
        "payload_type": 103,
        "packetization": 20,
        "payload_size": 60,
        "bandwidth": "Medium"
    },

    "AMR-NB": {
        "bitrate": 12200,
        "payload_type": 97,
        "packetization": 20,
        "payload_size": 31,
        "bandwidth": "Low"
    },

    "AMR-WB": {
        "bitrate": 23850,
        "payload_type": 98,
        "packetization": 20,
        "payload_size": 61,
        "bandwidth": "Medium"
    },

    "Speex": {
        "bitrate": 16000,
        "payload_type": 110,
        "packetization": 20,
        "payload_size": 40,
        "bandwidth": "Medium"
    },

    "iSAC": {
        "bitrate": 32000,
        "payload_type": 104,
        "packetization": 30,
        "payload_size": 120,
        "bandwidth": "Adaptive"
    },

    "iLBC": {
        "bitrate": 15200,
        "payload_type": 102,
        "packetization": 20,
        "payload_size": 38,
        "bandwidth": "Low"
    },

    "GSM": {
        "bitrate": 13200,
        "payload_type": 3,
        "packetization": 20,
        "payload_size": 33,
        "bandwidth": "Low"
    }
    
   #"Comfort Noise": {
    #   "bitrate": 0,
    #   "payload_type": 13,
    #   "packetization": 20,
    #   "payload_size": 2,
    #   "bandwidth": "Minimal"
   #}

}