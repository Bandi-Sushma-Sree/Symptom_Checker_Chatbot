from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import pandas as pd
from torch.utils.data import DataLoader


# Load saved components
model_path = "/content/drive/MyDrive/Symp_Check_max_accuracy"
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForSequenceClassification.from_pretrained(model_path)
model.eval()


# Load and preprocess test data
# Use raw string or double backslashes for Windows path
test_df = pd.read_csv(r'C:\Users\sushu\OneDrive\Desktop\Symp_Check\Master_Medical_QA_test.csv')
texts = test_df['question'].tolist()

import pickle
with open(f"{model_path}/label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

# Encode labels
true_labels = label_encoder.transform(test_df['answer'].astype(str).values)

class MedicalDataset(torch.utils.data.Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=512):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        encoding = self.tokenizer(
            self.texts[idx],
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        # Return dictionary of tensors, squeeze batch dimension, plus label tensor
        item = {key: val.squeeze(0) for key, val in encoding.items()}
        label = torch.tensor(self.labels[idx])
        return item, label


test_dataset = MedicalDataset(texts, true_labels, tokenizer)

test_loader = DataLoader(test_dataset, batch_size=16, shuffle=False)

predictions = []
with torch.no_grad():
    for batch in test_loader:
        inputs, labels = batch
        input_ids = inputs['input_ids']
        attention_mask = inputs['attention_mask']
        outputs = model(input_ids=input_ids, attention_mask=attention_mask)
        preds = torch.argmax(outputs.logits, dim=1)
        predictions.extend(preds.cpu().numpy())

from sklearn.metrics import accuracy_score, f1_score

acc = accuracy_score(true_labels, predictions)
f1 = f1_score(true_labels, predictions, average='weighted')

print(f"Test Accuracy: {acc:.4f}")
print(f"Test F1-score: {f1:.4f}")
