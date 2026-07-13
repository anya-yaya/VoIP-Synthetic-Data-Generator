"""
event_logger.py

Logs all events occurring during the VoIP simulation.
Each event contains:
- Simulation Time
- Session ID
- Event Type
- Additional Details
"""

import os

import os

import pandas as pd


class EventLogger:
    """
    Event Logger for the VoIP Simulator
    """

    def __init__(self):
        self.events = []

    def log(self, time, session_id, event, details=""):
        """
        Add a new event.

        Parameters
        ----------
        time : int/float
            Current simulation time.

        session_id : str
            Session identifier.

        event : str
            Event name
            Example:
            REGISTER
            INVITE
            TRYING
            RINGING
            ANSWERED
            MEDIA_START
            BYE

        details : str
            Optional description.
        """

        self.events.append({
            "Time": time,
            "Session_ID": session_id,
            "Event": event,
            "Details": details
        })

    def get_events(self):
        """
        Return all events.
        """
        return self.events

    def print_events(self):
        """
        Print all events in a readable format.
        """

        print("\n================ EVENT LOG ================\n")

        if len(self.events) == 0:
            print("No events recorded.\n")
            return

        for event in self.events:

            print(
                f"[{event['Time']:>5}] "
                f"Session={event['Session_ID']:<10} "
                f"Event={event['Event']:<15} "
                f"{event['Details']}"
            )

    def save_csv(self, filename="output/event_log.csv"):
        """
        Save all events to CSV.
        """
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        df = pd.DataFrame(self.events)

        df.to_csv(filename, index=False)

        print(f"\nEvent log saved to: {filename}")

    def clear(self):
        """
        Remove all stored events.
        """

        self.events.clear()

    def count(self):
        """
        Return total number of events.
        """

        return len(self.events)