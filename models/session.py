from models.observation import observation


class CodingSession:

    def __init__(self):
        self.observations = []

    def add_observation(self, observation):
        self.observations.append(observation)

    def remove_observation(self, index):
        self.observations.pop(index)

    def get_data(self):
        return self.observations