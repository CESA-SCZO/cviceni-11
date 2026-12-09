import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread 
from skimage.color import rgb2gray
from scipy.signal import convolve2d
from skimage.filters import gaussian
from skimage.measure import label, regionprops
from skimage.transform import rotate
from skimage.feature import SIFT, match_descriptors
from skimage.feature import plot_matched_features
plt.close('all')
plt.rcParams['image.cmap'] = 'gray'

# Ukol 1
# =============================================================================
# Načtěte obrázek sachovnice.png, převeďte na šedotónový. Obrázek zobrazte
# Pomocí Sobelových operátorů vytvořte obrazy zvýrazňující svislé a horizontální hrany.
# Vytvořte obrazy Ix2, Iy2, IxIy a vhodně je zobrazte
# Obrazy vyhlaďte gausovským filtrem s vhodně zvoleným parametrem sigma a zobrazte
# Procházejte celým obrazem a vypočtěte rohovou odezvu R pro každý pixel
# Matici vhodně naprahujte a zobrazte detekované rohy 
# =============================================================================

def CreateCornerMatrix(input_image, sigma, k):
    sobel_mask = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
    Idx = ...
    Idy = ...

    Ix2 = ...
    Iy2 = ...
    Ixy = ...

    Sx2 = ...
    Sy2 = ...
    Sxy = ...

    plt.figure()
    plt.subplot(2, 3, 1)
    plt.imshow(Ix2, vmin=0, vmax=1)
    plt.title("Ix2")
    plt.subplot(2, 3, 2)
    plt.imshow(Iy2, vmin=0, vmax=1)
    plt.title("Iy2")
    plt.subplot(2, 3, 3)
    plt.imshow(Ixy, vmin=0, vmax=1)
    plt.title("Ixy")
    plt.subplot(2, 3, 4)
    plt.imshow(Sx2, vmin=0, vmax=1)
    plt.title("Sx2")
    plt.subplot(2, 3, 5)
    plt.imshow(Sy2, vmin=0, vmax=1)
    plt.title("Sy2")
    plt.subplot(2, 3, 6)
    plt.imshow(Sxy, vmin=0, vmax=1)
    plt.title("Sxy")


    return ...


img = rgb2gray(imread('data/sachovnice.png'))
R_matrix = CreateCornerMatrix(img, 1, 0.06)
...



# Ukol 2
# =============================================================================
# Načtěte obrázky Santa_1.jpg a Santa_2.jpg, převeďte do rozsahu 0-1 a na šedotónový. 
# Pomocí SIFT párujte odpovídající si význačné body 
# =============================================================================

# Load and grayscale images
santa_1_rgb = imread('data/Santa_1.jpg')
santa_2_rgb = imread('data/Santa_2.jpg')
santa_1 = rgb2gray(santa_1_rgb)
santa_2 = rgb2gray(santa_2_rgb)

...

