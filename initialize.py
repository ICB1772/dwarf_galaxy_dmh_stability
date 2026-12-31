import numpy as np
from galpy.df import eddingtondf
from galpy.potential import PlummerPotential, NFWPotential
from particle_data import config, particles
from galpy.orbit import Orbit

pot_star = PlummerPotential(
    amp=config["M_star"],
    b=config["plummer_a_star"]
)

pot_dm = NFWPotential(
    amp=config["M_dm"],
    a=config["nfw_a_dm"]
)
pot_total = pot_star + pot_dm 

def initialize_particles():
    r_trunc = config["nfw_trunc_dm"]
    n_star = config["N_star"]
    n_dm = config["N_dm"]
    stars_pos = particles["stars"]["pos"]
    stars_vel = particles["stars"]["vel"]
    dm_pos = particles["dm"]["pos"]
    dm_vel = particles["dm"]["vel"]

    df_star = eddingtondf(
    pot=pot_total,
    denspot=pot_star,
    rmax=r_trunc
    )

    df_dm = eddingtondf(
    pot=pot_total,
    denspot=pot_dm,
    rmax=r_trunc
    )

    orbs_star = df_star.sample(n=n_star)
    orbs_dm = df_dm.sample(n=n_dm)
    
    stars_pos = np.column_stack([orbs_star.x(), orbs_star.y(), orbs_star.z()])
    stars_vel = np.column_stack([orbs_star.vx(), orbs_star.vy(), orbs_star.vz()])
    
    dm_pos = np.column_stack([orbs_dm.x(), orbs_dm.y(), orbs_dm.z()])
    dm_vel = np.column_stack([orbs_dm.vx(), orbs_dm.vy(), orbs_dm.vz()])

    particles["stars"]["pos"][:] = stars_pos
    particles["stars"]["vel"][:] = stars_vel

    particles["dm"]["pos"][:] = dm_pos
    particles["dm"]["vel"][:] = dm_vel
