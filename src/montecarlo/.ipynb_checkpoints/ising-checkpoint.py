import numpy as np
from .bitstring import BitString


class IsingHamiltonian:
    """
    Simple Ising Hamiltonian defined on a graph G.
    """

    def __init__(self, G):
        self.G = G
        self.mus = np.zeros(G.number_of_nodes())

    def set_mu(self, mus: np.array):
        """Set external field strengths."""
        self.mus = mus

    def energy(self, config):
        E = 0.0

        for i, j in self.G.edges():
            J = self.G.edges[i, j]["weight"]
            if config.config[i] == 0:
                s_i = -1
            else:
                s_i = 1

            if config.config[j] == 0:
                s_j = -1
            else:
                s_j = 1

            E += J * s_i * s_j

        for i in range(len(self.mus)):
            
            if config.config[i] == 0:
                s_i = -1
            else:
                s_i = 1
            
            E += self.mus[i] * s_i
            
        return E

        
    def compute_average_values(self, T:float):

        bs = BitString(len(self.mus))

        
        E  = 0.0   # <E>
        M  = 0.0   # <M>
        Z  = 0.0   # partition function
        EE = 0.0   # <E^2>
        MM = 0.0   # <M^2>
    
        beta = 1 / T
    
        # First: compute partition function Z
        for i in range(2**bs.N):
            bs.set_integer_config(i)
            E_i = self.energy(bs)
            Z += np.exp(-beta * E_i)
    
        # Second: compute expectation values
        for i in range(2**bs.N):
            bs.set_integer_config(i)
    
            # energy
            E_i = self.energy(bs)
    
            # magnetization: convert {0,1} → {-1,+1}
            spin = 2 * bs.config - 1
            M_i = np.sum(spin)
    
            # probability
            P = np.exp(-beta * E_i) / Z
    
            # accumulate averages
            E  += P * E_i
            M  += P * M_i
            EE += P * (E_i**2)
            MM += P * (M_i**2)
    
        # Heat capacity: fluctuation formula
        HC = (EE - E**2) / (T**2)
    
        # Magnetic susceptibility
        MS = (MM - M**2) / T
    
        return E, M, HC, MS

     
    
    def montecarlo_try(self, T: int, n_steps: int = 20000):




        
        beta = 1.0 / T
        N = len(self.G.nodes())

        # random initial config
        config = BitString(N)
        config.config = np.random.randint(0, 2, size=N)

        E_vals = []
        M_vals = []

        for _ in range(n_steps):

            # pick random site
            i = np.random.randint(N)

            # current energy
            E_old = self.energy(config)

            # propose flip
            old_spin = config.config[i]
            config.config[i] = 1 - config.config[i]

            # new energy
            E_new = self.energy(config)

            dE = E_new - E_old

            # Metropolis acceptance
            if dE > 0 and np.random.rand() > np.exp(-beta * dE):
                config.config[i] = old_spin  # reject

            # record observables
            E_vals.append(self.energy(config))
            M_vals.append(np.sum(config.config))

        E_vals = np.array(E_vals)
        M_vals = np.array(M_vals)

        E = np.mean(E_vals)
        M = np.mean(M_vals)

        HC = np.var(E_vals) / (T**2)
        MS = np.var(M_vals) / T

        return E, M, HC, MS