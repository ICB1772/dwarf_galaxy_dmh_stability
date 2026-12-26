import numpy as np
from galpy.potential import SCFPotential, scf_compute_coeffs_nbody

from particle_data import config, particles, scf

def scf_coeff_compute():
    Acos_star, Asin_star = scf_compute_coeffs_nbody(particles, config)(
        pos = particles["stars"]["pos"].T,
        N = config["N_star"],
        L = config["l_max"],
        mass = particles["stars"]["mass"],
        a = config["scf_a_star"]
    )

    Acos_dm, Asin_dm = scf_compute_coeffs_nbody(particles, config)(
        pos = particles["dm"]["pos"].T,
        N = config["N_dm"],
        L = config["l_max"],
        mass = particles["dm"]["mass"],
        a = config["scf_a_dm"]
    )
    scf["star_coefficients"] = np.column_stack([Acos_star.ravel(), Asin_star.ravel()])
    scf["dm_coefficients"] = np.column_stack([Acos_dm.ravel(), Asin_dm.ravel()])