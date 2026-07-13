"""
time_formatter.py

Converts simulation time (seconds) into a readable timestamp.
"""

from datetime import datetime, timedelta
from config.settings import SIMULATION_START_DATE

# Simulation starts at this time
SIMULATION_START_TIME = datetime.strptime(SIMULATION_START_DATE, "%Y-%m-%d %H:%M:%S")


def simulation_time_to_datetime(sim_time):
    """
    Convert simulation seconds into a datetime object.
    """

    if sim_time is None:
        return None

    return SIMULATION_START_TIME + timedelta(seconds=sim_time)


def simulation_time_to_string(sim_time):
    """
    Convert simulation seconds into
    YYYY-MM-DD HH:MM:SS
    """

    dt = simulation_time_to_datetime(sim_time)

    if dt is None:
        return ""

    return dt.strftime("%Y-%m-%d %H:%M:%S")