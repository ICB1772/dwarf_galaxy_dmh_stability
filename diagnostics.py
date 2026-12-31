import numpy as np

from galpy.potential import (
    SCFPotential,
    evaluateRforces,
    evaluatezforces,
    evaluatephitorques
)

from particle_data import config, particles, scf
from initialize import initialize_particles
from SCF_coefficients import scf_coeff_compute


# --------------------------------------------------
# 1. Diagnostic helper
# --------------------------------------------------

def check(name, arr):
    arr = np.asarray(arr)

    finite = np.all(np.isfinite(arr))

    print(f"\n{name}")
    print("  Shape:", arr.shape)
    print("  All finite:", finite)

    if np.any(np.isfinite(arr)):
        print("  Min:", np.nanmin(arr))
        print("  Max:", np.nanmax(arr))

    if not finite:
        print("  NaN count:", np.isnan(arr).sum())
        print("  Inf count:", np.isinf(arr).sum())


# --------------------------------------------------
# 2. Cartesian acceleration
# --------------------------------------------------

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


# --------------------------------------------------
# 3. Initialize particles
# --------------------------------------------------

print("\n========== INITIALIZATION ==========")

initialize_particles()

pos_star = particles["stars"]["pos"]
pos_dm = particles["dm"]["pos"]

vel_star = particles["stars"]["vel"]
vel_dm = particles["dm"]["vel"]

mass_star = particles["stars"]["mass"]
mass_dm = particles["dm"]["mass"]

check("Star positions", pos_star)
check("DM positions", pos_dm)

check("Star velocities", vel_star)
check("DM velocities", vel_dm)

check("Star masses", mass_star)
check("DM masses", mass_dm)

check("Star radii", np.linalg.norm(pos_star, axis=1))
check("DM radii", np.linalg.norm(pos_dm, axis=1))


# --------------------------------------------------
# 4. Compute SCF coefficients
# --------------------------------------------------

print("\n========== SCF COEFFICIENTS ==========")

scf_coeff_compute()

for name, coefficients in [
    ("Stars", scf["star_coefficients"]),
    ("Dark matter", scf["dm_coefficients"])
]:

    check(f"{name} Acos", coefficients[0])
    check(f"{name} Asin", coefficients[1])


# --------------------------------------------------
# 5. Construct potentials
# --------------------------------------------------

print("\n========== POTENTIAL CONSTRUCTION ==========")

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

print("Potential construction successful.")


# --------------------------------------------------
# 6. Evaluate accelerations
# --------------------------------------------------

print("\n========== ACCELERATIONS ==========")

acc_star = compute_cartesian_acc(pos_star, pot_total_scf)
acc_dm = compute_cartesian_acc(pos_dm, pot_total_scf)

check("Star accelerations", acc_star)
check("DM accelerations", acc_dm)


# --------------------------------------------------
# 7. Final summary
# --------------------------------------------------

print("\n========== FINAL SUMMARY ==========")

arrays = {
    "Star positions": pos_star,
    "DM positions": pos_dm,
    "Star velocities": vel_star,
    "DM velocities": vel_dm,
    "Star Acos": scf["star_coefficients"][0],
    "Star Asin": scf["star_coefficients"][1],
    "DM Acos": scf["dm_coefficients"][0],
    "DM Asin": scf["dm_coefficients"][1],
    "Star accelerations": acc_star,
    "DM accelerations": acc_dm
}

for name, arr in arrays.items():
    print(f"{name}: {'PASS' if np.all(np.isfinite(arr)) else 'FAIL'}")

print("\nDiagnostics complete. KDK was NOT executed.")