import numpy as np


class DataAnalytics:

    def __init__(self, data):
        self.array = np.array(data)


    def __validate_same_shape(self, other):
        return self.array.shape == other.array.shape



    def display(self):
        print(self.array)

    def shape(self):
        return self.array.shape

    def index(self, *idx):
        return self.array[idx]

    def slice(self, start, end):
        return self.array[start:end]

    def concatenate(self, other, axis=0):
        return np.concatenate((self.array, other.array), axis=axis)

    def split(self, sections):
        return np.array_split(self.array, sections)



    def add(self, other):

        if self.__validate_same_shape(other):
            return self.array + other.array

    def subtract(self, other):

        if self.__validate_same_shape(other):
            return self.array - other.array

    def multiply(self, other):

        if self.__validate_same_shape(other):
            return self.array * other.array

    def divide(self, other):

        if self.__validate_same_shape(other):
            return self.array / other.array

    def dot_product(self, other):
        return np.dot(self.array, other.array)

    def matrix_multiply(self, other):
        return np.matmul(self.array, other.array)



    def search(self, value):
        return np.where(self.array == value)

    def sort(self, descending=False):

        if descending:
            return np.sort(self.array)[::-1]

        return np.sort(self.array)

    def filter_greater(self, value):
        return self.array[self.array > value]

    def filter_less(self, value):
        return self.array[self.array < value]


    def sum(self):
        return np.sum(self.array)

    def mean(self):
        return np.mean(self.array)

    def median(self):
        return np.median(self.array)

    def std(self):
        return np.std(self.array)

    def variance(self):
        return np.var(self.array)


    def minimum(self):
        return np.min(self.array)

    def maximum(self):
        return np.max(self.array)

    def percentile(self, p):
        return np.percentile(self.array, p)

    def correlation(self, other):
        return np.corrcoef(self.array.flatten(),
                           other.array.flatten())[0][1]



    @classmethod
    def zeros(cls, shape):
        return cls(np.zeros(shape))



    @staticmethod
    def about():
        print("NumPy Analyzer using OOP")