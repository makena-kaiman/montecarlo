import numpy as np
from .bitstring import BitString
import copy

class MonteCarlo:

    def __init__(self, ham):
        self.ham = ham

    def run(self, T, n_samples, n_burn):

        beta = 1.0 / T

        N = len(self.ham.G.nodes())

        config = BitString(N)
        config.config = np.random.randint(0, 2, size=N)

        E_vals = []
        M_vals = []

        total_steps = n_burn + n_samples

        for step in range(total_steps):

            for i in range(N):

                E_old = self.ham.energy(config)

                new_config = copy.deepcopy(config)
                new_config.flip_site(i)

                E_new = self.ham.energy(new_config)

                dE = E_new - E_old

                W = min(1, np.exp(-beta * dE))

                r = np.random.rand()

                if W > r:
                    config = new_config

            if step >= n_burn:

                E_vals.append(self.ham.energy(config))
                M_vals.append(np.sum(2 * config.config - 1))

        E = np.mean(E_vals)
        M = np.mean(M_vals)

        return E_vals, M_vals