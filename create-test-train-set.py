import pandas as pd
from sklearn.model_selection import train_test_split

# Load the CSV file into a DataFrame
file_path = "data/Tsai_2015_GUIDE_seq.csv"  # Replace with your file path
df = pd.read_csv(file_path)

# Split the data into 90% train and 10% test
train_df, test_df = train_test_split(df, test_size=0.05, random_state=42)

# Save the test dataset to a new CSV file
test_file_path = (
    "data/Tsai_2015_GUIDE_seq_test.csv"  # Replace with your desired output file path
)
test_df.to_csv(test_file_path, index=False)
train_file_path = (
    "data/Tsai_2015_GUIDE_seq_train.csv"  # Replace with your desired output file path
)
train_df.to_csv(train_file_path, index=False)

print(f"Test dataset saved to {test_file_path}")
print(f"Train dataset saved to {train_file_path}")
