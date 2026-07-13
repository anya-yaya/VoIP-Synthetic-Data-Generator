"""
Global simulator configuration.
"""

# Number of registered users
NUMBER_OF_USERS = 30

# Number of communication sessions to simulate
NUMBER_OF_CALLS = 20

# Maximum simulation duration (seconds)
SIMULATION_DURATION = 24 * 60 * 60

# Base timestamp used while exporting simulation time
SIMULATION_START_DATE = "2026-07-01 09:00:00"

MAX_CALL_ARRIVAL_DELAY = SIMULATION_DURATION // 2  # Maximum delay for call arrival in seconds