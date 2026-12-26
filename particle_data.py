import numpy as np

config = {

    # Physical constants
    "G": 1.0,

    # Stellar component
    "M_star": 1.0,
    "plummer_a_star": 1.0,

    # Dark matter component
    "M_dm": 10.0,
    "plummer_a_dm": 5.0,
    "nfw_a_dm" : 3.0,
    "nfw_trunc_dm" : 30.0,
    
    # SCF expansion settings
    "n_max": 10,
    "l_max": 4,
    "scf_a_star" : 0.54,
    "scf_a_dm" : 2.7,

    # Integration settings
    "dt": 0.01,
    "total_time": 100.0,

    # Particle counts
    "N_star": 10000,
    "N_dm": 20000,

    # Reproducibility
    "seed": 42
}
particles = {

    "stars": {
        "pos": np.zeros((config["N_star"], 3)),
        "vel": np.zeros((config["N_star"], 3)),
        "mass": np.full(
            config["N_star"],
            config["M_star"] / config["N_star"]
        )
    },

    "dm": {
        "pos": np.zeros((config["N_dm"], 3)),
        "vel": np.zeros((config["N_dm"], 3)),
        "mass": np.full(
            config["N_dm"],
            config["M_dm"] / config["N_dm"]
        )
    }
}

scf = {

    "star_coefficients": None,
    "dm_coefficients": None,

    "time": 0.0
}
