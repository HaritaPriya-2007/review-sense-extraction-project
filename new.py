import re  # for text cleaning

# Clean text function
def clean_text(text):
    text = str(text).lower()                 # make all letters lowercase
    text = re.sub(r'[^a-z\s]', '', text)     # remove numbers, punctuation, special chars
    text = re.sub(r'\s+', ' ', text)         # remove extra spaces
    return text.strip()

# Apply cleaning to the 'Text' column
df['cleaned'] = df['Text'].apply(clean_text)

# Show few cleaned reviews
print(df[['Text', 'cleaned']].head())
