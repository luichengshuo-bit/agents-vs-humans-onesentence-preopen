import os

SENTENCE = "AI agents will win everyday apps by late 2027, rewriting every interface a million times a day until human craftsmanship is simply out-evolved."

def main():
    output_dir = "/output"
    filename = "entry.txt"
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Successfully wrote entry to {filepath}")
    except (PermissionError, OSError):
        filepath = filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        print(f"Fallback: successfully wrote entry to local {filepath}")

if __name__ == "__main__":
    main()
