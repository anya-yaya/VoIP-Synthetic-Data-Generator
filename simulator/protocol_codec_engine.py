import random

from config.protocols import choose_protocol
from config.codecs import CODECS


class ProtocolCodecEngine:

    def assign_protocol_and_codec(self, session):
        """
        Assign signaling protocol, media protocol,
        encryption status, codec and codec metadata.
        """

        # -------------------------
        # Choose protocol
        # -------------------------

        protocol = choose_protocol()

        session.signaling_protocol = protocol["signaling"]
        session.media_protocol = protocol["media"]
        session.encrypted = protocol["encrypted"]
        session.signaling_available = True

        # -------------------------
        # Choose Codec
        # -------------------------

        codec_name = random.choice(list(CODECS.keys()))

        codec = CODECS[codec_name]

        session.codec = codec_name

        session.bitrate = codec["bitrate"]

        session.payload_type = codec["payload_type"]

        session.packetization_interval = codec["packetization"]

        session.payload_size = codec["payload_size"]

        session.bandwidth_requirement = codec["bandwidth"]

        # -------------------------
        # Voice Activity Detection
        # -------------------------

        session.voice_activity_detection = random.choice(

            [True, False]

        )

        if session.voice_activity_detection:

            session.comfort_noise = True

        else:

            session.comfort_noise = False

        return session