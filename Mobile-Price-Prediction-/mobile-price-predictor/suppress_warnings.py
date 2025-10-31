import warnings
import sklearn

# Suppress the specific scikit-learn version warnings
warnings.filterwarnings("ignore", category=sklearn.exceptions.InconsistentVersionWarning)
