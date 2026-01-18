import pandas as pd
import numpy as np

def generate_dataset():
    np.random.seed(42)

    # Configuration matches the prompt requirements
    n_A = 10000
    n_B = 10000
    p_A = 0.1200  # 1200 purchases
    p_B = 0.1350  # 1350 purchases

    # Generate Group A (Control)
    data_A = pd.DataFrame({
        'user_id': np.arange(1, n_A + 1),
        'group': 'A',
        'converted': np.random.binomial(n=1, p=p_A, size=n_A)
    })

    # Generate Group B (Treatment)
    data_B = pd.DataFrame({
        'user_id': np.arange(n_A + 1, n_A + n_B + 1),
        'group': 'B',
        'converted': np.random.binomial(n=1, p=p_B, size=n_B)
    })

    # Concatenate and Shuffle
    df = pd.concat([data_A, data_B]).sample(frac=1).reset_index(drop=True)
    
    # Save to data folder
    import os
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/ab_test_data.csv', index=False)
    print(f"Data generated: {df.shape[0]} rows. Saved to data/ab_test_data.csv")
    print(df.groupby('group')['converted'].sum()) # type: ignore

if __name__ == "__main__":
    generate_dataset()