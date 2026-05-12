"""
Professional Tkinter GUI Frontend for Resume Matching Engine
Displays all results and intermediate stages in a professional interface
Uses ONLY standard library (tkinter) - No rule violations
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import math
from typing import Dict, List

# Import from main modules
from constants import RESUMES, JOBS, TOTAL_RESUMES, DECIMAL_PLACES
from preprocessing import preprocess_all_resumes, preprocess_all_jds
from utils import build_vocabulary
from tfidf import (
    calculate_document_frequencies,
    calculate_idf_values,
    calculate_tfidf_vectors
)
from jd_vectors import create_jd_binary_vectors
from similarity import cosine_similarity
from ranking import rank_all_candidates


class ResumeMatchingEngineGUI:
    """Professional GUI for Resume Matching Engine"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Resume Matching Engine - Professional Analysis")
        self.root.geometry("1200x800")
        
        # Configure style
        self.setup_style()
        
        # Data storage
        self.results = None
        self.resume_skills = None
        self.jd_skills = None
        self.vocabulary = None
        self.tfidf_vectors = None
        self.jd_vectors = None
        self.df = None
        self.idf = None
        
        # Create main layout
        self.create_header()
        self.create_toolbar()
        self.create_notebook()
        
    def setup_style(self):
        """Configure professional styling"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colors
        bg_color = '#f0f0f0'
        primary_color = '#2c3e50'
        secondary_color = '#3498db'
        success_color = '#27ae60'
        
        style.configure('TFrame', background=bg_color)
        style.configure('Header.TLabel', font=('Arial', 18, 'bold'), background=primary_color, foreground='white')
        style.configure('TNotebook', background=bg_color)
        style.configure('TNotebookpane', background=bg_color)
        
        self.primary_color = primary_color
        self.secondary_color = secondary_color
        self.success_color = success_color
        
    def create_header(self):
        """Create professional header"""
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=60)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        title = tk.Label(
            header_frame,
            text="Resume Matching Engine",
            font=('Arial', 20, 'bold'),
            bg=self.primary_color,
            fg='white'
        )
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        subtitle = tk.Label(
            header_frame,
            text="Professional AI-Powered Candidate Ranking System",
            font=('Arial', 11, 'italic'),
            bg=self.primary_color,
            fg='#ecf0f1'
        )
        subtitle.pack(side=tk.LEFT, padx=20, pady=10)
        
    def create_toolbar(self):
        """Create toolbar with action buttons"""
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=10, pady=10)
        
        # Run Analysis Button
        run_btn = tk.Button(
            toolbar,
            text="▶ RUN ANALYSIS",
            command=self.run_analysis,
            bg=self.success_color,
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            cursor='hand2'
        )
        run_btn.pack(side=tk.LEFT, padx=5)
        
        # Export Button
        export_btn = tk.Button(
            toolbar,
            text="💾 EXPORT RESULTS",
            command=self.export_results,
            bg=self.secondary_color,
            fg='white',
            font=('Arial', 11, 'bold'),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            cursor='hand2'
        )
        export_btn.pack(side=tk.LEFT, padx=5)
        
        # Status Label
        self.status_label = tk.Label(
            toolbar,
            text="Ready. Click 'RUN ANALYSIS' to start.",
            font=('Arial', 10),
            fg='#555'
        )
        self.status_label.pack(side=tk.RIGHT, padx=10)
        
    def create_notebook(self):
        """Create tabbed interface"""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Final Results (Main)
        self.tab_results = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_results, text="📊 Final Results")
        self.create_results_tab()
        
        # Tab 2: Normalized Skills
        self.tab_normalized = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_normalized, text="📝 Normalized Skills")
        self.create_normalized_tab()
        
        # Tab 3: Vocabulary
        self.tab_vocabulary = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_vocabulary, text="📚 Vocabulary")
        self.create_vocabulary_tab()
        
        # Tab 4: IDF Values
        self.tab_idf = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_idf, text="🔢 IDF Values")
        self.create_idf_tab()
        
        # Tab 5: Similarity Scores
        self.tab_similarity = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_similarity, text="📈 Similarity Scores")
        self.create_similarity_tab()
        
        # Tab 6: TF-IDF Vectors
        self.tab_tfidf = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_tfidf, text="⚡ TF-IDF Vectors")
        self.create_tfidf_tab()
        
    def create_results_tab(self):
        """Create final results tab"""
        # Results for each JD
        for idx, job in enumerate(JOBS):
            jd_id = job["id"]
            company = job["company"]
            role = job["role"]
            
            # JD Frame
            jd_frame = ttk.LabelFrame(
                self.tab_results,
                text=f"{jd_id} — {company} ({role})",
                padding=15
            )
            jd_frame.pack(fill=tk.X, padx=10, pady=10)
            
            # Results container
            results_container = tk.Frame(jd_frame, bg='white', relief=tk.SUNKEN, bd=1)
            results_container.pack(fill=tk.BOTH, expand=True)
            
            # Store reference for later update
            setattr(self, f'results_{jd_id}', results_container)
            
    def create_normalized_tab(self):
        """Create normalized skills tab"""
        # Create scrollable text area
        self.normalized_text = tk.Text(
            self.tab_normalized,
            height=30,
            font=('Courier', 9),
            wrap=tk.WORD,
            relief=tk.SUNKEN,
            bd=1
        )
        self.normalized_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.normalized_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.normalized_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.normalized_text.yview)
        
    def create_vocabulary_tab(self):
        """Create vocabulary tab"""
        # Search frame
        search_frame = ttk.Frame(self.tab_vocabulary)
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(search_frame, text="Search Skills:").pack(side=tk.LEFT, padx=5)
        self.vocab_search = ttk.Entry(search_frame, width=30)
        self.vocab_search.pack(side=tk.LEFT, padx=5)
        self.vocab_search.bind('<KeyRelease>', self.update_vocabulary_display)
        
        # Vocabulary text
        self.vocabulary_text = tk.Text(
            self.tab_vocabulary,
            height=30,
            font=('Courier', 10),
            wrap=tk.WORD,
            relief=tk.SUNKEN,
            bd=1
        )
        self.vocabulary_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(self.vocabulary_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.vocabulary_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.vocabulary_text.yview)
        
    def create_idf_tab(self):
        """Create IDF values tab"""
        self.idf_text = tk.Text(
            self.tab_idf,
            height=30,
            font=('Courier', 10),
            wrap=tk.WORD,
            relief=tk.SUNKEN,
            bd=1
        )
        self.idf_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(self.idf_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.idf_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.idf_text.yview)
        
    def create_similarity_tab(self):
        """Create similarity scores tab"""
        # Create table
        tree_frame = ttk.Frame(self.tab_similarity)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        hsb = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        
        # Treeview
        self.similarity_tree = ttk.Treeview(
            tree_frame,
            columns=('Resume', 'JD-1', 'JD-2', 'JD-3'),
            height=20,
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )
        
        vsb.config(command=self.similarity_tree.yview)
        hsb.config(command=self.similarity_tree.xview)
        
        # Define columns
        self.similarity_tree.column('#0', width=0, stretch=tk.NO)
        self.similarity_tree.column('Resume', anchor=tk.W, width=200)
        self.similarity_tree.column('JD-1', anchor=tk.CENTER, width=120)
        self.similarity_tree.column('JD-2', anchor=tk.CENTER, width=120)
        self.similarity_tree.column('JD-3', anchor=tk.CENTER, width=120)
        
        # Headings
        self.similarity_tree.heading('#0', text='', anchor=tk.W)
        self.similarity_tree.heading('Resume', text='Resume / Candidate', anchor=tk.W)
        self.similarity_tree.heading('JD-1', text='ML Engineer', anchor=tk.CENTER)
        self.similarity_tree.heading('JD-2', text='Backend Engineer', anchor=tk.CENTER)
        self.similarity_tree.heading('JD-3', text='Frontend Engineer', anchor=tk.CENTER)
        
        self.similarity_tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
    def create_tfidf_tab(self):
        """Create TF-IDF vectors tab"""
        # Resume selection
        select_frame = ttk.Frame(self.tab_tfidf)
        select_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(select_frame, text="Select Resume:").pack(side=tk.LEFT, padx=5)
        
        resume_names = [f"{r['id']} - {r['name']}" for r in RESUMES]
        self.tfidf_var = tk.StringVar(value=resume_names[0])
        resume_combo = ttk.Combobox(
            select_frame,
            textvariable=self.tfidf_var,
            values=resume_names,
            state='readonly',
            width=40
        )
        resume_combo.pack(side=tk.LEFT, padx=5)
        resume_combo.bind('<<ComboboxSelected>>', self.update_tfidf_display)
        
        # TF-IDF text
        self.tfidf_text = tk.Text(
            self.tab_tfidf,
            height=25,
            font=('Courier', 10),
            wrap=tk.WORD,
            relief=tk.SUNKEN,
            bd=1
        )
        self.tfidf_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(self.tfidf_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tfidf_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.tfidf_text.yview)
        
    def run_analysis(self):
        """Run complete analysis pipeline"""
        try:
            self.status_label.config(text="Running analysis...", fg='#f39c12')
            self.root.update()
            
            # Stage 1: Preprocessing
            self.resume_skills = preprocess_all_resumes(RESUMES)
            self.jd_skills = preprocess_all_jds(JOBS)
            
            # Stage 2: Vocabulary
            self.vocabulary = build_vocabulary(self.resume_skills)
            
            # Stage 3: Document Frequencies
            self.df = calculate_document_frequencies(self.resume_skills)
            
            # Stage 4: IDF
            self.idf = calculate_idf_values(self.vocabulary, self.df, TOTAL_RESUMES)
            
            # Stage 5: TF-IDF Vectors
            self.tfidf_vectors = calculate_tfidf_vectors(
                self.resume_skills, self.vocabulary, self.idf
            )
            
            # Stage 6: JD Binary Vectors
            self.jd_vectors = create_jd_binary_vectors(self.jd_skills, self.vocabulary)
            
            # Stage 7: Ranking
            resume_names = {r["id"]: r["name"] for r in RESUMES}
            self.results = rank_all_candidates(
                self.tfidf_vectors, self.jd_vectors, resume_names, JOBS,
                cosine_similarity, 3
            )
            
            # Update all tabs
            self.update_results_tab()
            self.update_normalized_tab()
            self.update_vocabulary_tab()
            self.update_idf_tab()
            self.update_similarity_tab()
            self.update_tfidf_display()
            
            self.status_label.config(text="✓ Analysis complete!", fg=self.success_color)
            messagebox.showinfo("Success", "Analysis completed successfully!")
            
        except Exception as e:
            self.status_label.config(text="✗ Error occurred", fg='#e74c3c')
            messagebox.showerror("Error", f"An error occurred:\n\n{str(e)}")
    
    def update_results_tab(self):
        """Update final results display"""
        for job in JOBS:
            jd_id = job["id"]
            container = getattr(self, f'results_{jd_id}')
            
            # Clear previous content
            for widget in container.winfo_children():
                widget.destroy()
            
            # Get rankings
            ranked = self.results[jd_id]
            
            # Display results
            for rank, (resume_id, name, score) in enumerate(ranked, 1):
                row_frame = tk.Frame(container, bg='white', relief=tk.RAISED, bd=1)
                row_frame.pack(fill=tk.X, pady=5, padx=5)
                
                # Rank badge
                rank_label = tk.Label(
                    row_frame,
                    text=str(rank),
                    bg=self.secondary_color,
                    fg='white',
                    font=('Arial', 12, 'bold'),
                    width=3,
                    relief=tk.SUNKEN
                )
                rank_label.pack(side=tk.LEFT, padx=10, pady=5)
                
                # Name
                name_label = tk.Label(
                    row_frame,
                    text=f"{name}",
                    font=('Arial', 12, 'bold'),
                    bg='white',
                    anchor=tk.W
                )
                name_label.pack(side=tk.LEFT, padx=10, pady=5, fill=tk.X, expand=True)
                
                # Score bar
                score_percent = int(score * 100)
                score_text = f"{score:.2f}"
                
                score_frame = tk.Frame(row_frame, bg='white')
                score_frame.pack(side=tk.RIGHT, padx=10, pady=5)
                
                score_bar = tk.Frame(
                    score_frame,
                    bg='lightgray',
                    width=150,
                    height=20,
                    relief=tk.SUNKEN,
                    bd=1
                )
                score_bar.pack(side=tk.LEFT, padx=5)
                
                # Fill bar based on score
                fill_width = int(150 * score)
                fill_color = '#27ae60' if score > 0.6 else '#f39c12' if score > 0.3 else '#e74c3c'
                fill = tk.Frame(score_bar, bg=fill_color, width=fill_width, height=18)
                fill.place(x=1, y=1)
                
                score_label = tk.Label(
                    score_frame,
                    text=score_text,
                    font=('Arial', 11, 'bold'),
                    bg='white',
                    width=6
                )
                score_label.pack(side=tk.LEFT, padx=5)
    
    def update_normalized_tab(self):
        """Update normalized skills display"""
        self.normalized_text.delete(1.0, tk.END)
        
        content = "NORMALIZED & DEDUPLICATED RESUME SKILLS\n"
        content += "=" * 80 + "\n\n"
        
        for resume in RESUMES:
            resume_id = resume["id"]
            name = resume["name"]
            skills = self.resume_skills.get(resume_id, [])
            
            content += f"{resume_id} - {name}\n"
            content += f"  Total Skills: {len(skills)}\n"
            content += f"  Skills: {', '.join(skills)}\n\n"
        
        self.normalized_text.insert(1.0, content)
        self.normalized_text.config(state=tk.DISABLED)
    
    def update_vocabulary_tab(self):
        """Update vocabulary display"""
        self.update_vocabulary_display()
    
    def update_vocabulary_display(self, event=None):
        """Display filtered vocabulary"""
        self.vocabulary_text.config(state=tk.NORMAL)
        self.vocabulary_text.delete(1.0, tk.END)
        
        search_term = self.vocab_search.get().lower()
        
        # Filter vocabulary
        filtered = [s for s in self.vocabulary if search_term in s.lower()] if search_term else self.vocabulary
        
        content = f"SHARED VOCABULARY\n"
        content += f"Total: {len(self.vocabulary)} skills | Filtered: {len(filtered)} skills\n"
        content += "=" * 80 + "\n\n"
        
        # Display in columns
        for i, skill in enumerate(filtered):
            content += f"{skill:30s}"
            if (i + 1) % 2 == 0:
                content += "\n"
        
        self.vocabulary_text.insert(1.0, content)
        self.vocabulary_text.config(state=tk.DISABLED)
    
    def update_idf_tab(self):
        """Update IDF values display"""
        self.idf_text.config(state=tk.NORMAL)
        self.idf_text.delete(1.0, tk.END)
        
        content = "IDF (INVERSE DOCUMENT FREQUENCY) VALUES\n"
        content += "=" * 80 + "\n"
        content += f"{'Skill':<35} {'DF':>5} {'IDF':>10}\n"
        content += "-" * 80 + "\n"
        
        for skill in sorted(self.idf.keys()):
            df_val = self.df.get(skill, 1)
            idf_val = self.idf[skill]
            content += f"{skill:<35} {df_val:>5} {idf_val:>10.4f}\n"
        
        self.idf_text.insert(1.0, content)
        self.idf_text.config(state=tk.DISABLED)
    
    def update_similarity_tab(self):
        """Update similarity scores display"""
        # Clear tree
        for item in self.similarity_tree.get_children():
            self.similarity_tree.delete(item)
        
        # Add rows
        for resume in RESUMES:
            resume_id = resume["id"]
            name = resume["name"]
            
            scores = []
            for jd_id in ['JD-1', 'JD-2', 'JD-3']:
                score = cosine_similarity(self.tfidf_vectors[resume_id], self.jd_vectors[jd_id])
                scores.append(f"{score:.2f}")
            
            self.similarity_tree.insert(
                '', tk.END,
                values=(f"{resume_id} - {name}", scores[0], scores[1], scores[2])
            )
    
    def update_tfidf_display(self, event=None):
        """Update TF-IDF vector display for selected resume"""
        self.tfidf_text.config(state=tk.NORMAL)
        self.tfidf_text.delete(1.0, tk.END)
        
        selected = self.tfidf_var.get()
        resume_id = selected.split(' - ')[0]
        
        vector = self.tfidf_vectors[resume_id]
        skills = self.resume_skills[resume_id]
        
        content = f"TF-IDF VECTOR FOR RESUME {resume_id}\n"
        content += "=" * 80 + "\n\n"
        content += f"{'Skill':<35} {'TF-IDF Score':>15}\n"
        content += "-" * 80 + "\n"
        
        for i, skill in enumerate(self.vocabulary):
            score = vector[i]
            if score > 0:  # Only show non-zero scores
                content += f"{skill:<35} {score:>15.6f}\n"
        
        self.tfidf_text.insert(1.0, content)
        self.tfidf_text.config(state=tk.DISABLED)
    
    def export_results(self):
        """Export results to file"""
        if not self.results:
            messagebox.showwarning("Warning", "Please run analysis first!")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
        
        try:
            with open(file_path, 'w') as f:
                f.write("RESUME MATCHING ENGINE - RESULTS\n")
                f.write("=" * 80 + "\n\n")
                
                for job in JOBS:
                    jd_id = job["id"]
                    company = job["company"]
                    role = job["role"]
                    ranked = self.results[jd_id]
                    
                    f.write(f"{jd_id} — {company} ({role})\n")
                    for rank, (resume_id, name, score) in enumerate(ranked, 1):
                        f.write(f"  {rank}. {name} ({score:.2f})\n")
                    f.write("\n")
            
            messagebox.showinfo("Success", f"Results exported to:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export:\n{str(e)}")


def main():
    """Run the GUI"""
    root = tk.Tk()
    app = ResumeMatchingEngineGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
