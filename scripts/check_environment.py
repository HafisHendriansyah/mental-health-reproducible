import sys

import numpy
import pandas
import matplotlib
import seaborn
import sklearn
import nltk
import xgboost
import torch

print("Python:", sys.version.split()[0])
print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Seaborn:", seaborn.__version__)
print("Scikit-learn:", sklearn.__version__)
print("NLTK:", nltk.__version__)
print("XGBoost:", xgboost.__version__)
print("PyTorch:", torch.__version__)

print("CUDA available:", torch.cuda.is_available())
print("\nEnvironment check completed successfully.")
