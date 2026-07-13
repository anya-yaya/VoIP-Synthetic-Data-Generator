import simpy


class SimulationEngine:

    def __init__(self):

        self.env = simpy.Environment()

    def run(self):

        self.env.run()