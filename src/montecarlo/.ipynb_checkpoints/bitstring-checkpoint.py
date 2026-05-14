import numpy as np

class BitString:
    """
    Simple class to implement a config of bits
    """

    def __init__(self, N):
        self.N = N
        self.config = np.zeros(N, dtype=int)

    def __repr__(self):
        out = ""
        for i in self.config:
            out += str(i)
        return out

    def __eq__(self, other):
        return all(self.config == other.config)

    def __len__(self):
        return len(self.config)

    def on(self):
        return int(np.sum(self.config))

    def off(self):
        return int(self.N - np.sum(self.config))

    def flip_site(self, i):
        self.config[i] = 1 - self.config[i]

    def integer(self):
        value = 0
        for bit in self.config:
            value = 2 * value + bit
        return value

    def set_config(self, s: list[int]):
        if len(s) != self.N:
            raise ValueError("Length must match N")
        for bit in s:
            if bit not in (0, 1):
                raise ValueError("Only 0s and 1s allowed")
        self.config = np.array(s, dtype=int)

    def set_integer_config(self, dec:int):
        if dec < 0:
            raise ValueError("Integer must be non-negative")
        if dec >= 2**self.N:
            raise ValueError("Integer too large for this BitString length")

        binary = format(dec, '0{}b'.format(self.N))
        self.config = np.array([int(b) for b in binary], dtype=int)