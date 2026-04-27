import customtkinter as ctk
from tkinter import messagebox
from analyzer import analyze_all_resumes
from file_manager import save_ranking, save_shortlist, save_resume, save_excel_report
from utils import write_log


# ================= APP CONFIG =================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class ResumeAnalyzerApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("AI Resume Screening Dashboard")
        self.geometry("1250x720")
        self.resizable(False, False)

        write_log("Premium GUI Started")

        # ================= SIDEBAR =================
        self.sidebar = ctk.CTkFrame(self, width=260, corner_radius=0,
                                    fg_color=("#d4d4d8", "#191c22"))
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(
            self.sidebar,
            text="🤖 AI HR Suite",
            font=ctk.CTkFont(size=26, weight="bold")
        ).pack(pady=(35, 10),padx=(10,30))

        ctk.CTkLabel(
            self.sidebar,
            text="Smart Resume Screening",
            text_color="gray"
        ).pack(pady=(0, 25))

        ctk.CTkButton(self.sidebar, text="➕ Add Resume",
                      height=40, command=self.open_add_resume).pack(pady=12, padx=20)

        ctk.CTkButton(self.sidebar, text="📊 Analyze Pipeline",
                      height=40, command=self.analyze_pipeline).pack(pady=12, padx=20)

        self.theme_btn = ctk.CTkButton(self.sidebar, text="🌗 Toggle Theme",
                                       height=40, command=self.toggle_theme)
        self.theme_btn.pack(pady=12, padx=20)

        ctk.CTkButton(self.sidebar, text="❌ Exit",
                      fg_color="#ef4444", hover_color="#dc2626",
                      height=40, command=self.destroy).pack(pady=30, padx=20)

        # ================= MAIN AREA =================
        self.main = ctk.CTkFrame(self, fg_color="transparent")
        self.main.pack(fill="both", expand=True)

        # HEADER
        header = ctk.CTkLabel(self.main,
                              text="📊 Resume Analytics Dashboard",
                              font=ctk.CTkFont(size=32, weight="bold"))
        header.pack(pady=(20, 5))

        sub = ctk.CTkLabel(self.main,
                           text="AI powered hiring intelligence",
                           text_color="gray")
        sub.pack(pady=(0, 20))

        # ================= STATS CARDS =================
        self.card_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        self.card_frame.pack(pady=10)

        self.total_card = self.create_card("📄 Total Resumes", "0")
        self.top_card = self.create_card("🏆 Top Score", "0")
        self.avg_card = self.create_card("📈 Average Score", "0")

        # ================= PROGRESS =================
        self.progress = ctk.CTkProgressBar(self.main, width=450, height=18)
        self.progress.pack(pady=15)
        self.progress.set(0)

        # ================= SEARCH =================
        search_frame = ctk.CTkFrame(self.main)
        search_frame.pack(pady=10)

        self.search_entry = ctk.CTkEntry(search_frame, width=300,
                                         placeholder_text="Search Candidate...")
        self.search_entry.pack(side="left", padx=(1,10))

        ctk.CTkButton(search_frame, text="🔍 Search",
                      command=self.search_candidate).pack(side="left", padx=(10,1))

        # ================= RANKING TABLE =================
        self.table = ctk.CTkTextbox(self.main, width=800, height=320,
                        corner_radius=15, font=("Consolas", 15),fg_color=("#d4d4d8", "#2e2f31"))
        self.table.pack(pady=20)

        # ================= FOOTER =================
        self.status = ctk.CTkLabel(self.main, text="Status: Ready",
                                   text_color="gray")
        self.status.pack(pady=5)

        self.results = []

    # ================= CARD DESIGN =================
    def create_card(self, title, value):
        frame = ctk.CTkFrame(self.card_frame, width=220, height=110,
                             corner_radius=18)
        frame.pack(side="left", padx=20)

        ctk.CTkLabel(frame, text=title, width=220,height=90, font=ctk.CTkFont(size=18)).pack(pady=(15, 1))
        value_label = ctk.CTkLabel(frame, text=value,
                                   font=ctk.CTkFont(size=28, weight="bold"))
        value_label.pack(pady=(2,20))

        return value_label

    # ================= THEME =================
    def toggle_theme(self):
        current = ctk.get_appearance_mode()
        ctk.set_appearance_mode("light" if current == "Dark" else "dark")

    # ================= ADD RESUME WINDOW =================
    def open_add_resume(self):
        win = ctk.CTkToplevel(self)
        win.title("Add Resume")
        win.geometry("650x550")

        ctk.CTkLabel(win, text="Paste Candidate Resume",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=15)

        name = ctk.CTkEntry(win, placeholder_text="Candidate Name", width=420)
        name.pack(pady=10)

        text = ctk.CTkTextbox(win, width=560, height=300)
        text.pack(pady=10)

        def save():
            candidate_name = name.get().strip().lower()
            resume_data = text.get("1.0", "end-1c").strip()

            if not candidate_name:
                messagebox.showerror("Error", "Enter candidate name")
                return

            if not resume_data:
                messagebox.showerror("Error", "Resume text empty hai")
                return

            save_resume(candidate_name, resume_data)
            messagebox.showinfo("Success", "Resume Saved Successfully!")
            win.destroy()

        ctk.CTkButton(win, text="💾 Save Resume", height=40,
                      command=save).pack(pady=20)

    # ================= ANALYSIS =================
    def analyze_pipeline(self):
        self.table.delete("1.0", "end")
        self.progress.set(0.2)
        self.status.configure(text="Status: Analyzing resumes...")

        self.results = analyze_all_resumes()
        save_ranking(self.results)
        save_shortlist(self.results)
        save_excel_report(self.results)

        self.progress.set(1)

        scores = [s for _, s in self.results]
        total = len(scores)
        top = max(scores) if scores else 0
        avg = int(sum(scores)/total) if scores else 0

        self.total_card.configure(text=str(total))
        self.top_card.configure(text=str(top))
        self.avg_card.configure(text=str(avg))

        self.table.insert("end", "🏆 RANKING\n")
        self.table.insert("end", "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")

        for i, (name, score) in enumerate(self.results, 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else " "
            self.table.insert("end", f"{medal} {i}. {name.upper():20} → {score}\n")

        self.status.configure(text="Status: Analysis Complete ✅")
        messagebox.showinfo("Done", "AI Analysis Complete!")

    # ================= SEARCH =================
    def search_candidate(self):
        name = self.search_entry.get().lower()
        self.table.delete("1.0", "end")

        for n, s in self.results:
            if name in n:
                self.table.insert("end", f"{n.upper()} → {s}\n")


if __name__ == "__main__":
    app = ResumeAnalyzerApp()
    app.mainloop()