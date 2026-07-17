from models.observation import Observation


class CodingSession:

    def __init__(self):
        self.observations = []

    def __len__(self):
        return len(self.observations)

    def add_observation(self, observation: Observation):
        self.observations.append(observation)

    def remove_observation(self, index: int):
        self.observations.pop(index)

    def get_data(self):
        return self.observations