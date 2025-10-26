class Agent:

    def __init__(self, code_name: str, clearance_level: int):
        self.code_name = code_name
        self.__clearance_level = clearance_level

    def report(self):
        print(f'Agent {self.code_name} reporting. Clearance Level: {self.clearance_level}')

    @property
    def clearance_level(self):
        return self.__clearance_level

    @clearance_level.setter
    def clearance_level(self, level: int):
        if 1 < level < 5:
            self.__clearance_level = level
        else:
            raise ValueError(f'clearance_level property can be 1 > clearance_level < 5 only.')
