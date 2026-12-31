import pandas as pd
import torch 
from tqdm import tqdm
from sklearn.model_selection import train_test_split

torch.cuda.empty_cache()

new = pd.read_csv('NEW_FEATURE_BY_USER.csv')

user_df = new.groupby('user', as_index=False)['label'].first() # group by users, so that posts from the same users do not appear in both data splits

# 80 train, 20 val+test
train_users, temp_users = train_test_split(
    user_df, test_size=0.20, stratify=user_df['label'], random_state=42
)

# 10/10 val/test
val_users, test_users = train_test_split(
    temp_users, test_size=0.50, stratify=temp_users['label'], random_state=42
)

# filter the original dataframe using the split user IDs
train_df = new[new['user'].isin(train_users['user'])].reset_index(drop=True)
val_df = new[new['user'].isin(val_users['user'])].reset_index(drop=True)
test_df = new[new['user'].isin(test_users['user'])].reset_index(drop=True)

assert set(train_df['user']).isdisjoint(set(val_df['user']))
assert set(train_df['user']).isdisjoint(set(test_df['user']))
assert set(val_df['user']).isdisjoint(set(test_df['user']))

print(f"Train: {len(train_df)} rows ({train_df['user'].nunique()} users)")
print(f"Val:   {len(val_df)} rows ({val_df['user'].nunique()} users)")
print(f"Test:  {len(test_df)} rows ({test_df['user'].nunique()} users)")

# check label counts and percentages across all splits
for name, df in [('Train', train_df), ('Val', val_df), ('Test', test_df)]:
    print(f"=== {name} Set ({len(df)} rows, {df['user'].nunique()} users) ===")
    summary = pd.DataFrame({
        'Row_Count': df['label'].value_counts(),
        'Row_%': (df['label'].value_counts(normalize=True) * 100).round(2),
        'Unique_Users': df.groupby('label')['user'].nunique()
    })
    print(summary, "\n")


train_df.to_csv("BY_USER_TRAIN.csv", index=False)
val_df.to_csv("BY_USER_VAL.csv", index=False)
test_df.to_csv("BY_USER_TEST.csv", index=False)
