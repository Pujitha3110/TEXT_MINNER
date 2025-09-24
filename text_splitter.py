import multitasking
from sentiment_ranking import score_paragraph

@multitasking.task
def score(chunk_data, index):
    """Background task to analyze one paragraph"""
    out = score_paragraph(chunk_data)
    print(f"[Para {index}] Score = {out}")
    return out

if __name__ == "__main__":
    # Safely open the file
    with open("largeText.txt", "r", encoding="utf-8", errors="ignore") as f:
        huge_text = f.read()

    # Split into paragraphs, skip empty ones
    chunks = [c.strip() for c in huge_text.split("\n") if c.strip()]

    # Process each paragraph in parallel
    for i, chunk in enumerate(chunks, start=1):
        score(chunk, i)

    # Wait for all threads to finish before exiting
    multitasking.wait_for_tasks()
