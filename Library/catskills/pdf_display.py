# region imports
from AlgorithmImports import *
# endregion
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis, gaussian_kde
from scipy.special import erf
import matplotlib.transforms as mtransforms

def pdf_display(A, xlabel, filename = "plot.png", figsize=(10,6), title=None):
    # Calculate statistics
    mean_return = np.mean(A)
    std_dev = np.std(A)
    skewness = skew(A)
    kurt = kurtosis(A)

    # Kernel Density Estimation
    kde = gaussian_kde(A)
    x_range = np.linspace(A.min(), A.max(), 1000)
    pdf = kde(x_range)

    # Create the plot
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(x_range, pdf, label='KDE')

    # Add a normal distribution for comparison
    normal_pdf = 1 / (std_dev * np.sqrt(2 * np.pi)) * np.exp(-(x_range - mean_return)**2 / (2 * std_dev**2))
    ax.plot(x_range, normal_pdf, 'r--', label='Normal Distribution')

    # Add vertical lines for mean and +/- 1 std dev
    ax.axvline(mean_return, color='green', linestyle=':', label='Mean')
    ax.axvline(mean_return + std_dev, color='orange', linestyle=':', label='+1 Std Dev')
    ax.axvline(mean_return - std_dev, color='orange', linestyle=':')
    if title:
        plt.title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel('Density')
    ax.legend()

    plt.hist(A, density=True, bins=20, color='lightblue');

    # Show plot
    plt.savefig(filename, dpi=300, bbox_inches='tight')

    return fig, ax
