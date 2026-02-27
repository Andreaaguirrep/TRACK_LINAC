########################      ######################## 
######################## DEFS ######################## 
########################      ######################## 
def plot_transverse_phase_space_intensity(p_array, gridsize=200):
    x  = p_array.rparticles[0] * 1e3   # mm
    px = p_array.rparticles[1] * 1e3   # mrad
    y  = p_array.rparticles[2] * 1e3   # mm
    py = p_array.rparticles[3] * 1e3   # mrad

    plt.figure(figsize=(12,5))

    plt.subplot(1,2,1)
    hb1 = plt.hexbin(x, px, gridsize=gridsize, bins='log')
    plt.xlabel("x [mm]")
    plt.ylabel("px [mrad]")
    plt.title("Transverse phase space (x–px)")
    plt.grid(True)
    cb1 = plt.colorbar(hb1)
    cb1.set_label("log₁₀(N)")

    plt.subplot(1,2,2)
    hb2 = plt.hexbin(y, py, gridsize=gridsize, bins='log')
    plt.xlabel("y [mm]")
    plt.ylabel("py [mrad]")
    plt.title("Transverse phase space (y–py)")
    plt.grid(True)
    cb2 = plt.colorbar(hb2)
    cb2.set_label("log₁₀(N)")

    plt.tight_layout()


def plot_longitudinal_phase_space_intensity(p_array, gridsize=200):
    z  = p_array.rparticles[4] * 1e3   # mm
    dp = p_array.rparticles[5]         # Δp/p

    plt.figure(figsize=(6,5))
    hb = plt.hexbin(z, dp, gridsize=gridsize, bins='log')
    plt.xlabel("z [mm]")
    plt.ylabel("Δp / p")
    plt.title("Longitudinal phase space")
    plt.grid(True)
    cb = plt.colorbar(hb)
    cb.set_label("log₁₀(N)")

def plot_initial_profiles_intensity(p_array):
    labels = ['x [mm]', 'px', 'y [mm]', 'py', 'z [mm]', 'Δp/p']
    scales = [1e3, 1, 1e3, 1, 1e3, 1]

    plt.figure(figsize=(12,8))

    for i in range(6):
        plt.subplot(3,2,i+1)
        plt.hist(
            p_array.rparticles[i]*scales[i],
            bins=150,
            density=True
        )
        plt.xlabel(labels[i])
        plt.ylabel("Probability density")
        plt.grid(True)

    plt.tight_layout()


def plot_xy_spot(p_array, gridsize=200):
    x = p_array.rparticles[0] * 1e3   # mm
    y = p_array.rparticles[2] * 1e3   # mm

    plt.figure(figsize=(6,5))
    hb = plt.hexbin(x, y, gridsize=gridsize, bins='log')
    plt.xlabel("x [mm]")
    plt.ylabel("y [mm]")
    plt.title("Transverse beam spot (x–y)")
    plt.grid(True)
    cb = plt.colorbar(hb)
    cb.set_label("log₁₀(N)")
    plt.tight_layout()

########################      ######################## 
######################## DEFS ######################## 
########################      ######################## 


import corner

def plot_phase_space_corner(p_array):

    # Build matrix (N particles × 6 dimensions)
    data = np.vstack([
        p_array.rparticles[0] * 1e3,   # x [mm]
        p_array.rparticles[1] * 1e2,   # px [%]
        p_array.rparticles[2] * 1e3,   # y [mm]
        p_array.rparticles[3] * 1e2,   # py [%]
        p_array.rparticles[4] * 1e3,   # z [mm]
        p_array.rparticles[5] * 1e2    # dp/p [%]
    ]).T

    labels = [
        "x [mm]",
        "px [%]",
        "y [mm]",
        "py [%]",
        "z [mm]",
        "δ [%]"
    ]

    # fig = corner.corner(
    #     data,
    #     labels=labels,
    #     bins=100,
    #     plot_density=True,
    #     plot_datapoints=False,
    #     fill_contours=True,
    #     levels=[0.68, 0.95],
    #     show_titles=False
    # )

    fig = corner.corner(
    data,
    labels=labels,
    bins=100,
    color="tab:blue",          # sets contour + histogram color
    plot_density=True,
    plot_datapoints=False,
    fill_contours=True,
    levels=[0.68, 0.95]


    )

    plt.show()



import numpy as np
import matplotlib.pyplot as plt
import itertools


def plot_phase_space_matrix(p_array, bins=120, gridsize=120, cmap="rainbow"):

    # Extract coordinates (with nice beam-physics units)
    data = {
        "x [mm]":  p_array.rparticles[0] * 1e3,
        "px [mrad]": p_array.rparticles[1] * 1e3,
        "y [mm]":  p_array.rparticles[2] * 1e3,
        "py [mrad]": p_array.rparticles[3] * 1e3,
        "z [mm]":  p_array.rparticles[4] * 1e3,
        "δ [%]":   p_array.rparticles[5] * 100,
    }

    labels = list(data.keys())
    values = list(data.values())
    ndim = len(labels)

    fig, axs = plt.subplots(ndim, ndim, figsize=(2.5*ndim, 2.5*ndim))

    for i in range(ndim):
        for j in range(ndim):

            ax = axs[i, j]

            if i == j:
                # 1D histogram
                # ax.hist(values[i], bins=bins, density=True, color="black")

                import matplotlib.cm as cm

                cmap_obj = cm.get_cmap(cmap)
                main_color = cmap_obj(0.7)   # pick a nice bright tone

                hist, edges = np.histogram(values[i], bins=bins, density=True)
                centers = 0.5 * (edges[:-1] + edges[1:])

                ax.fill_between(
                    centers,
                    hist,
                    color=main_color,
                    alpha=0.8
                )
            elif i > j:
                # 2D hexbin density
                hb = ax.hexbin(
                    values[j],
                    values[i],
                    gridsize=gridsize,
                    bins="log",
                    cmap=cmap
                )
            else:
                # Upper triangle hidden
                ax.set_visible(False)

            # Clean axis labels
            if i == ndim - 1 and j <= i:
                ax.set_xlabel(labels[j])
            else:
                ax.set_xticklabels([])

            if j == 0 and i >= j:
                ax.set_ylabel(labels[i])
            else:
                ax.set_yticklabels([])

    plt.tight_layout()
    return fig


import matplotlib.pyplot as plt
import numpy as np

def plot_phase_space_projections(p_array_t, gridsize=200, cmap='plasma'):
    """
    Plot 2D phase space projections from an OCELOT ParticleArray.

    Parameters
    ----------
    p_array_t : ParticleArray
        Tracked particle array (after lattice tracking).
    gridsize : int, optional
        Resolution of the hexbin grid (default is 200).
    cmap : str, optional
        Matplotlib colormap (default is 'plasma').
    """

    # Extract tracked particle coordinates
    x  = p_array_t.rparticles[0] * 1e3   # mm
    xp = p_array_t.rparticles[1] * 1e3   # mrad
    y  = p_array_t.rparticles[2] * 1e3   # mm
    yp = p_array_t.rparticles[3] * 1e3   # mrad
    z  = p_array_t.rparticles[4] * 1e3   # mm
    dp = p_array_t.rparticles[5]         # Δp/p (dimensionless)

    fig, axs = plt.subplots(2, 2, figsize=(10, 8))

    # (a) x - x'
    hb = axs[0, 0].hexbin(x, xp, gridsize=gridsize, cmap=cmap, bins='log')
    axs[0, 0].set_xlabel("x (mm)")
    axs[0, 0].set_ylabel("x' (mrad)")

    # (b) y - y'
    axs[0, 1].hexbin(y, yp, gridsize=gridsize, cmap=cmap, bins='log')
    axs[0, 1].set_xlabel("y (mm)")
    axs[0, 1].set_ylabel("y' (mrad)")

    # (c) x - y
    axs[1, 0].hexbin(x, y, gridsize=gridsize, cmap=cmap, bins='log')
    axs[1, 0].set_xlabel("x (mm)")
    axs[1, 0].set_ylabel("y (mm)")

    # (d) z - δ
    axs[1, 1].hexbin(z, dp, gridsize=gridsize, cmap=cmap, bins='log')
    axs[1, 1].set_xlabel("z (mm)")
    axs[1, 1].set_ylabel("δ = Δp/p")

    # Colorbar (linked to first hexbin)
    plt.tight_layout()
    cbar = fig.colorbar(hb, ax=axs.ravel().tolist())
    cbar.set_label("Density (log scale)")

    plt.show()