import random
import copy
from threading import Lock


class SingletonMeta(type):
    _instances = {}
    _lock = Lock()

    def __call__(cls, *args, **kwargs):
        with cls._lock:
            if cls not in cls._instances:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
            elif args or kwargs:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
        return cls._instances[cls]


class GameOfLife(metaclass=SingletonMeta):
    
    def __init__(self, width=25, height=25):
        self.width = width
        self.height = height
        self.counter = 0
        self.world = self.generate_random_world()
        self.old_world = copy.deepcopy(self.world)

    def generate_random_world(self):
        return [[random.randint(0, 1) for _ in range(self.width)] for _ in range(self.height)]

    @staticmethod
    def __get_near(world, row, col):
        count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                neighbor_row = row + i
                neighbor_col = col + j
                if 0 <= neighbor_row < len(world) and 0 <= neighbor_col < len(world[0]):
                    count += world[neighbor_row][neighbor_col]
        return count

    def form_new_generation(self):
        self.old_world = copy.deepcopy(self.world)
        new_world = [[0 for _ in range(self.width)] for _ in range(self.height)]

        for i in range(self.height):
            for j in range(self.width):
                near_count = self.__get_near(self.world, i, j)

                if self.world[i][j] == 1:
                    if near_count < 2 or near_count > 3:
                        new_world[i][j] = 0
                    else:
                        new_world[i][j] = 1
                else:
                    if near_count == 3:
                        new_world[i][j] = 1

        self.world = new_world
        self.counter += 1
        print(f"Новое поколение: {self.counter}")  # Отладка

    def reset(self, width=25, height=25):
        self.width = width
        self.height = height
        self.counter = 0
        self.world = self.generate_random_world()
        self.old_world = copy.deepcopy(self.world)