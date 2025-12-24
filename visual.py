import numpy as np
import cigvis
from cigvis import colormap

dsub = np.load('subseis.npy')
horizon = np.fromfile('horizon.dat', np.float32).reshape(*dsub.shape[:2])

node = cigvis.create_slices(dsub,
                            pos=[129, 341, 149],
                            clim=[-1e4, 1e4],
                            cmap='gray')
node += cigvis.create_surfaces(horizon,
                               volume=dsub,
                               value_type='amp',
                               cmap='Petrel',
                               clim=[-1e4, 1e4])

cigvis.plot3D(node, axis_scales=(2, 1, 6))