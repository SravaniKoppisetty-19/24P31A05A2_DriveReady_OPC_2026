 from sentence_transformers import SentenceTransformer

SENTENCE = "My name is DSP"

def main():
    model_1 = SentenceTransformer("all-MiniLM-L6-v2")
    model_2 = SentenceTransformer("all-mpnet-base-v2")

    vector_1 = model_1.encode(SENTENCE)
    vector_2 = model_2.encode(SENTENCE)

    print("Sentence:", SENTENCE)
    print("all-MiniLM-L6-v2 vector shape:", vector_1.shape)
    print("all-mpnet-base-v2 vector shape:", vector_2.shape)

if __name__ == "__main__":
    main()
