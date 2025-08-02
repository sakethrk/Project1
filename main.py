from scipy.io import loadmat

# Load the model
model_data = loadmat('trainedNetwork.mat')

# Extract relevant data
print(model_data)  # View the structure of the loaded model
