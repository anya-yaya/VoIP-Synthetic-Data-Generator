import random

SCENARIO_WEIGHTS = {

    "COMPLETED": 0.60,

    "BUSY": 0.10,

    "NO_ANSWER": 0.08,

    "FAILED": 0.07,

    "REJECTED": 0.07,

    "DROPPED": 0.08

}


def choose_scenario():

    return random.choices(

        list(SCENARIO_WEIGHTS.keys()),

        list(SCENARIO_WEIGHTS.values())

    )[0]