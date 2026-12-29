"""python depth.py <guide folder>: turns Blender's depth pictures into plain arrays"""
import os, sys, glob; os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
import cv2, numpy as np
for f in glob.glob(sys.argv[1] + '/*_z0001.exr'): z = cv2.imread(f, cv2.IMREAD_UNCHANGED); np.save(f.replace('_z0001.exr', '_z.npy'), z[..., 0] if z.ndim == 3 else z)
