"""
statistics.py

Generates summary statistics for the synthetic VoIP dataset.
"""

from collections import Counter


class Statistics:

    def __init__(self, sessions):
        self.sessions = sessions

    # ---------------------------------------------------
    # Call Outcome Statistics
    # ---------------------------------------------------

    def call_outcomes(self):

        return Counter(

            session.call_outcome

            for session in self.sessions

        )

    # ---------------------------------------------------
    # Codec Statistics
    # ---------------------------------------------------

    def codec_distribution(self):

        return Counter(

            session.codec

            for session in self.sessions

        )

    # ---------------------------------------------------
    # Media Protocol Statistics
    # ---------------------------------------------------

    def media_protocol_distribution(self):

        return Counter(

            session.media_protocol

            for session in self.sessions

        )

    # ---------------------------------------------------
    # Signaling Protocol Statistics
    # ---------------------------------------------------

    def signaling_protocol_distribution(self):

        return Counter(

            session.signaling_protocol

            for session in self.sessions

        )

    # ---------------------------------------------------
    # Encryption Statistics
    # ---------------------------------------------------

    def encryption_statistics(self):

        encrypted = sum(

            session.encrypted

            for session in self.sessions

        )

        unencrypted = len(self.sessions) - encrypted

        return {

            "Encrypted": encrypted,

            "Not Encrypted": unencrypted

        }

    # ---------------------------------------------------
    # Average Duration
    # ---------------------------------------------------

    def average_duration(self):

        durations = [

            session.duration

            for session in self.sessions

            if session.duration > 0

        ]

        if len(durations) == 0:

            return 0

        return round(

            sum(durations) / len(durations),

            2

        )

    # ---------------------------------------------------
    # Average Packet Count
    # ---------------------------------------------------

    def average_packet_count(self):

        packets = [

            session.packet_count

            for session in self.sessions

        ]

        if len(packets) == 0:

            return 0

        return round(

            sum(packets) / len(packets),

            2

        )

    # ---------------------------------------------------
    # Print Summary
    # ---------------------------------------------------

    def print_summary(self):

        print("\n====================================")
        print("      DATASET SUMMARY")
        print("====================================\n")

        print(f"Total Sessions : {len(self.sessions)}")

        print("\nCall Outcomes")

        for k, v in self.call_outcomes().items():

            print(f"{k:<15} {v}")

        print("\nCodec Distribution")

        for k, v in self.codec_distribution().items():

            print(f"{k:<20} {v}")

        print("\nMedia Protocol Distribution")

        for k, v in self.media_protocol_distribution().items():

            print(f"{k:<10} {v}")

        print("\nSignaling Protocol Distribution")

        for k, v in self.signaling_protocol_distribution().items():

            print(f"{k:<10} {v}")

        print("\nEncryption")

        for k, v in self.encryption_statistics().items():

            print(f"{k:<20} {v}")

        print(f"\nAverage Duration      : {self.average_duration()} sec")

        print(f"Average Packet Count  : {self.average_packet_count()}")

        print("\n====================================")