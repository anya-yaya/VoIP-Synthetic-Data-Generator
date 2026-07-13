"""
Stores all completed communication sessions.
"""

import pandas as pd
from utils.time_formatter import simulation_time_to_string
import os

class SessionRepository:

    def __init__(self):

        self.sessions = []

    def add(self, session):

        self.sessions.append(session)

    def get_all(self):

        return self.sessions

    def count(self):

        return len(self.sessions)

    def clear(self):

        self.sessions.clear()

    def export_csv(self, filename="output/communication_sessions.csv"):

        data = []

        for s in self.sessions:

            data.append({

                "Session_ID": s.session_id,

                "Caller_ID": s.caller_id,

                "Callee_ID": s.callee_id,

                "Caller_IP": s.caller_ip,

                "Callee_IP": s.callee_ip,

                "Start_Time": simulation_time_to_string(s.start_time),

                "End_Time": simulation_time_to_string(s.end_time),

                "Duration_sec": s.duration,

                "Signaling_Protocol": s.signaling_protocol,

                "Signaling_Available": s.signaling_available,

                "Media_Protocol": s.media_protocol,

                "Codec": s.codec,

                "Bitrate": s.bitrate,

                "Payload_Type": s.payload_type,

                "Packetization_ms": s.packetization_interval,

                "Payload_Size": s.payload_size,

                "Bandwidth": s.bandwidth_requirement,

                "Voice_Activity_Detection": s.voice_activity_detection,

                "Comfort_Noise": s.comfort_noise,

                "Comfort_Noise_Packets": s.comfort_noise_packets,

                "Call_Outcome": s.call_outcome,

                "Media_Encryption": s.encrypted,

                "Packet_Count": s.packet_count,

                "WAV_File_Reference": s.wav_reference

            })

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        df = pd.DataFrame(data)

        df.to_csv(filename, index=False)

        print(f"\nDataset exported successfully to {filename}")

        return df