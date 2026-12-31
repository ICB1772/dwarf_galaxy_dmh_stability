# dwarf_galaxy_dmh_stability
A self-gravitating n-body simulation of dwarf galaxies, using Self Consistent Field potentials and a Kick-Drift-Kick simulation architecture.

#Libraries
- Galpy, NumPy, Plotly

#Conditions
- Stellar density: plummer
- DMH cored: plummer
- DMH cusped: NFW
- Distribution function: isotropic eddington inversion
- Coordinates: cartesian
- Units: internal generalized
- SCF method: hernquist/ostriker -- galpy native
- Simulation algorithm: KDK

#Files
- Initialize.py: Particle position and velocity distribution
- Particle_data.py: Data architecture for parameters and particle arrays
- SCF_coefficients.py: Computes SCF coefficients from particle data
- Static_render.py: plotly visual of distribution
- KDK_v1.py: version one of the Kick-Drift-Kick simulator.
- Diagnostics.py: Numerical diagnostics created during the development of KDKv1.
