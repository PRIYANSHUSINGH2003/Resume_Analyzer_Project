from file_manager import save_resume
from utils import write_log

def add_resume_from_user():
    print("\nEnter Candidate Name:")
    name = input(">> ").strip().lower()

    print("\nPaste Resume (Type END to finish):")

    lines = []
    while True:
        line = input()
        if line.upper() == "END":
            break
        lines.append(line)

    resume_text = "\n".join(lines)
    save_resume(name, resume_text)

    write_log(f"Manual resume added: {name}")
    print("Resume saved successfully!\n")