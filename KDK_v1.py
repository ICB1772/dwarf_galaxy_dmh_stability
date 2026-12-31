import numpy as np
from galpy.potential import SCFPotential, evaluateRforces, evaluatezforces, evaluatephitorques
from particle_data import config, particles, scf
from SCF_coefficients import scf_coeff_compute
from initialize import initialize_particles

time = scf["time"]
max_time = config["total_time"]
dt = config["dt"]

pos_star = particles["stars"]["pos"]
pos_dm = particles["dm"]["pos"]
vel_star = particles["stars"]["vel"]
vel_dm = particles["dm"]["vel"]

species = [
    (pos_star, vel_star),
    (pos_dm, vel_dm),
]

def compute_cartesian_acc(pos, pot):
    x, y, z = pos[:, 0], pos[:, 1], pos[:, 2]
    R = np.hypot(x, y)
    phi = np.arctan2(y, x)

    FR = evaluateRforces(pot, R, z, phi=phi)
    Fz = evaluatezforces(pot, R, z, phi=phi)
    tau_phi = evaluatephitorques(pot, R, z, phi=phi)

    inv_R = np.zeros_like(R)
    np.divide(1.0, R, out=inv_R, where=R > 0)
    Fphi = tau_phi * inv_R
    
    cos_p = x * inv_R
    sin_p = y * inv_R
    
    ax = FR * cos_p - Fphi * sin_p
    ay = FR * sin_p + Fphi * cos_p
    az = Fz
    
    return np.column_stack((ax, ay, az))

initialize_particles()

scf_coeff_compute()

pot_star_scf = SCFPotential(
    Acos=scf["star_coefficients"][0],
    Asin=scf["star_coefficients"][1],
    a=config["scf_a_star"]
)
pot_dm_scf = SCFPotential(
    Acos=scf["dm_coefficients"][0],
    Asin=scf["dm_coefficients"][1],
    a=config["scf_a_dm"]
)

pot_total_scf = pot_star_scf + pot_dm_scf

accs = [compute_cartesian_acc(pos_star, pot_total_scf), compute_cartesian_acc(pos_dm, pot_total_scf)]



# Simulation below



while time < max_time:
    for (pos, vel), acc in zip(species, accs):
        vel += 0.5 * dt * acc
        pos += dt * vel
        
    scf_coeff_compute()

    pot_star_scf = SCFPotential(
        Acos=scf["star_coefficients"][0],
        Asin=scf["star_coefficients"][1],
        a=config["scf_a_star"]
    )
    pot_dm_scf = SCFPotential(
        Acos=scf["dm_coefficients"][0],
        Asin=scf["dm_coefficients"][1],
        a=config["scf_a_dm"]
    )
    
    pot_total_scf = pot_star_scf + pot_dm_scf

    accs = [compute_cartesian_acc(pos_star, pot_total_scf), compute_cartesian_acc(pos_dm, pot_total_scf)]

    for (pos, vel), acc in zip(species, accs):
        vel += 0.5 * dt * acc

    time += dt