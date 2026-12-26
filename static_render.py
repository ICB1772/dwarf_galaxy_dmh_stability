from particle_data import config, particles, scf
from initialize import initialize_particles
import plotly.graph_objects as go
import numpy as np

initialize_particles()

positions = particles["stars"]["pos"]
star_dist = np.linalg.norm(positions, axis=1)

# 1. Core Stars (Bright Blue to Yellow)
fig = go.Figure(
    data=go.Scatter3d(
        x=positions[:, 0],
        y=positions[:, 1],
        z=positions[:, 2],
        mode="markers",
        name="Stars",
        marker=dict(
            size=2,
            color=star_dist,
            colorscale=[[0.0, "#99F8FF"], [0.4, "#F2FF9B"], [1.0, "#FEFCF0"]],
            opacity=0.9,
        ),
    )
)

# 2. Fuzzy Glare Layer (Larger, low-opacity duplicate of stars for a soft halo)
fig.add_trace(
    go.Scatter3d(
        x=positions[:, 0],
        y=positions[:, 1],
        z=positions[:, 2],
        mode="markers",
        name="Star Glare",
        marker=dict(
            size=9,
            color=star_dist,
            colorscale=[[0.0, "#46FFFF"], [0.4, "#AFFFF4"], [1.0, "#E1F9FB"]],
            opacity=0.08,
        ),
    )
)

# 3. Cosmic Purple Dark Matter
fig.add_trace(
    go.Scatter3d(
        x=particles["dm"]["pos"][:, 0],
        y=particles["dm"]["pos"][:, 1],
        z=particles["dm"]["pos"][:, 2],
        mode="markers",
        name="Dark Matter",
        opacity=0.5,
        marker=dict(
            size=0.2,
            color="#6A0DAD",  # Deep cosmic purple
        ),
    )
)

# 4. Pure Black Background & Hidden Axes
fig.update_layout(
    paper_bgcolor="black",
    plot_bgcolor="black",
    showlegend=False,
    margin=dict(l=0, r=0, b=0, t=0),
    scene=dict(
        bgcolor="black",
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
    ),
)

fig.show()
