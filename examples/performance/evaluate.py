"""Count indexed reads for a fixed workload. Run with Python 3."""

from search import first


class Sequence:
    def __init__(self, values):
        self._values = values
        self.probes = 0

    def __len__(self):
        return len(self._values)

    def __getitem__(self, index):
        if type(index) is not int or not 0 <= index < len(self):
            raise IndexError(index)
        self.probes += 1
        return self._values[index]


def evaluate():
    total = 0
    for size in (0, 1, 7, 64, 128):
        for step in (1, 3):
            values = [2 * (i // step) - 5 for i in range(size)]
            for target in range(-6, 2 * size - 3):
                expected = values.index(target) if target in values else -1
                seq = Sequence(values)
                actual = first(seq, target)
                if type(actual) is not int or actual != expected:
                    raise ValueError((size, step, target, expected, actual))
                total += seq.probes
    return total


if __name__ == "__main__":
    print("probes:", evaluate())
