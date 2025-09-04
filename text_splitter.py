import multitasking
from sentiment_ranking import score_paragraph

@multitasking.task
def score(chunk_data, index=None):  # multitasking adds index automatically
    out = score_paragraph(chunk_data)
    print(f"[{index}] {out}")
    return out

if __name__ == "__main__":
    with open("randomparas.txt", encoding="utf-8") as f:
        huge_text = f.read()

    chunks = huge_text.split("\n")  # splitting the huge text into paragraphs
    for i, chunk in enumerate(chunks):
        score(chunk, i)  # pass chunk + index

    multitasking.wait_for_tasks()
