"""
dependency_engine.py

Applies dependency rules to keep every communication
session internally consistent.
"""

from simulator.packet_engine import calculate_packet_count

class DependencyEngine:

    def validate(self, session):

        """
        Apply dependency rules to a session.
        """

        # ---------------------------------------
        # Rule 1
        # Failed / Busy / Rejected / No Answer
        # No Media Exists
        # ---------------------------------------

        if session.call_outcome in [

            "Busy",

            "Failed",

            "Rejected",

            "No Answer"

        ]:

            session.duration = 0

            session.packet_count = 0

            session.wav_reference = None

        # ---------------------------------------
        # Rule 2 & 3:
        # Completed Calls/ Dropped Calls
        # ---------------------------------------

        elif session.call_outcome in ["Completed", "Dropped"]:

            session.packet_count = calculate_packet_count(

                session.duration,

                session.codec

            )

            session.wav_reference = f"{session.session_id}.wav"

            # ------------------------------------------------
            # Comfort Noise generation
            # ------------------------------------------------

            if session.comfort_noise:

                session.comfort_noise_packets = round(

                     session.packet_count * 0.05

         )

            else:

                session.comfort_noise_packets = 0            

                  
        # ---------------------------------------
        # Rule 4
        # RTP cannot be encrypted
        # ---------------------------------------

        if session.media_protocol == "RTP":

            session.encrypted = False

        # ---------------------------------------
        # Rule 5
        # SRTP must be encrypted
        # ---------------------------------------

        elif session.media_protocol == "SRTP":

            session.encrypted = True

        # ---------------------------------------
        # Rule 6
        # SIP-TLS normally uses SRTP
        # ---------------------------------------

        if session.signaling_protocol == "SIP-TLS":

            session.media_protocol = "SRTP"

            session.encrypted = True

        # ---------------------------------------
        # Rule 7
        # Duration cannot be negative
        # ---------------------------------------

        if session.duration < 0:

            session.duration = 0

        return session