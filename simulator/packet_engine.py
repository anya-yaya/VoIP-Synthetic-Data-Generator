from config.codecs import CODECS


def calculate_packet_count(duration_seconds, codec_name):

    codec = CODECS[codec_name]

    interval = codec["packetization"]

    if duration_seconds <= 0:
        return 0

    return int((duration_seconds * 1000) / interval)


'''
example usage:
duration = 120 sec
packetisation = 20 ms
120 * 1000 / 20 = 6000 packets
'''