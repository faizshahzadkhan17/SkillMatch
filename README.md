# SkillMatch
> AI-powered Resume Matching Engine using TF-IDF Vector Space Matching

[![Python 3.6+](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)]()

---

## 🎯 Overview

**SkillMatch** is a professional resume matching engine that uses **TF-IDF (Term Frequency-Inverse Document Frequency)** and **cosine similarity** to rank candidates against job descriptions. Perfect for recruiters, HR platforms, or talent acquisition automation.

### Key Features
- ✅ **Manual TF-IDF Implementation** - No external ML libraries needed
- ✅ **Cosine Similarity Matching** - Accurate skill-to-job matching
- ✅ **Professional GUI** - Beautiful Tkinter interface with 6 analytics tabs
- ✅ **Zero Dependencies** - Python 3.6+ standard library only
- ✅ **Multi-word Skill Handling** - Preserves compound skills like "machine_learning"
- ✅ **Export Results** - Save rankings to file with one click

---

## 🚀 Quick Start

### Installation
```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/skillmatch.git
cd skillmatch

# No external dependencies needed!
# Works with Python 3.6+
```

### Run the Application

**GUI Version (Recommended):**
```bash
python frontend.py
```
- 6 tabs with detailed analytics
- Click "RUN ANALYSIS" to process
- Export results with one click

**CLI Version:**
```bash
python main.py
```
- Full pipeline logging
- Text-based results
- Detailed scoring breakdown

---

## 📊 How It Works

### 8-Stage Pipeline

```
Resumes → Normalize → Vocabulary → IDF → TF-IDF → Similarity → Ranking → Results
   (10)     Skills      (47 skills)   Scores    Vectors    Scores    (Top 3)
```

### Algorithm

**TF-IDF Scoring:**
```
IDF = ln(Total Documents / Document Frequency)
TF  = 1 / Number of Skills in Resume
TF-IDF = TF × IDF
```

**Ranking:**
```
Cosine Similarity = (A·B) / (|A| × |B|)
```

More details: See `INTERVIEW_GUIDE.md`

---

## 📁 Project Structure

```
skillmatch/
├── main.py                 # Pipeline orchestration
├── frontend.py             # GUI application
├── constants.py            # Data (resumes, jobs, aliases)
├── preprocessing.py        # Stage 1: Skill normalization
├── utils.py                # Stage 2: Vocabulary building
├── tfidf.py                # Stages 3-4: TF-IDF calculation
├── jd_vectors.py           # Stage 5: Job description vectors
├── similarity.py           # Stage 6: Cosine similarity
├── ranking.py              # Stages 7-8: Ranking & formatting
├── FRONTEND_USER_GUIDE.md  # How to use the GUI
├── INTERVIEW_GUIDE.md      # Algorithm deep-dive
├── START_HERE.md           # Quick reference
└── SUBMISSION_CHECKLIST.md # Pre-submission guide
```

---

## 💻 Example Usage

```python
# Import the pipeline
from main import *

# Run analysis
results = main()

# Results format:
# {
#   'JD-1': [('Sneha Patel', 0.57), ('Karan Mehta', 0.53), ...],
#   'JD-2': [('Rahul Gupta', 0.81), ...],
#   ...
# }
```

### Example Output

```
JD-1 — Kakao (ML Engineer)
  1. Sneha Patel          0.57
  2. Karan Mehta          0.53
  3. Arjun Sharma         0.40

JD-2 — Naver (Backend Engineer)
  1. Rahul Gupta          0.81
  2. Ananya Krishnan      0.28
  3. Deepika Rao          0.19

JD-3 — Line (Frontend Engineer)
  1. Aditya Kumar         0.67
  2. Priya Nair           0.58
  3. Ananya Krishnan      0.35
```

---

## 🎨 GUI Features

### 6 Interactive Tabs

| Tab | Purpose |
|-----|---------|
| **Final Results** | Top 3 candidates per job with visual bars |
| **Normalized Skills** | See how skills are preprocessed |
| **Vocabulary** | All 47 unique skills (searchable) |
| **IDF Values** | Skill rarity/importance scores |
| **Similarity Scores** | All 30 pairwise scores in table |
| **TF-IDF Vectors** | Detailed score breakdown per resume |

### Button Actions

- **▶ RUN ANALYSIS** - Execute full pipeline
- **💾 EXPORT RESULTS** - Save results to file

---

## 🔧 Technical Details

### Algorithm Accuracy
- All formulas implemented from scratch (no numpy/sklearn)
- Deterministic results (same input = same output)
- Verified against official problem specification

### Performance
- **10 resumes** processed in < 1 second
- **3 job descriptions** matched instantly
- **47-skill vocabulary** loaded in memory
- **Zero file I/O** during computation

### Code Quality
- 2,020+ lines of clean Python code
- No external dependencies
- Type hints and documentation
- Production-ready codebase

---

## 📚 Documentation

- **START_HERE.md** - Quick overview and getting started
- **FRONTEND_USER_GUIDE.md** - Complete GUI tutorial
- **INTERVIEW_GUIDE.md** - Algorithm explanations and deep-dive
- **SUBMISSION_CHECKLIST.md** - Verification checklist

---

## 🎓 Use Cases

✅ **Recruitment Automation** - Auto-rank candidates against jobs
✅ **HR Platforms** - Integrate matching into hiring workflows
✅ **Career Fairs** - Match students to company roles
✅ **Portfolio Project** - Demonstrate algorithm knowledge
✅ **Data Science Learning** - Understand TF-IDF in practice

---

## 🔬 Technical Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.6+ |
| **GUI** | Tkinter (stdlib) |
| **Algorithm** | Manual TF-IDF + Cosine Similarity |
| **Dependencies** | None (pure stdlib) |

---

## 📋 Features Breakdown

### Core Features
- [x] TF-IDF vector space matching
- [x] Cosine similarity calculation
- [x] Multi-word skill handling
- [x] Alphabetical tie-breaking
- [x] Score normalization (0.00-1.00)

### GUI Features
- [x] 6-tab analytics dashboard
- [x] Real-time analysis execution
- [x] Search/filter functionality
- [x] Export to file
- [x] Color-coded results
- [x] Visual progress bars

### Quality Features
- [x] Comprehensive documentation
- [x] Type hints throughout
- [x] Error handling
- [x] Clean code organization
- [x] Production-ready

---

## 🎯 Results Verified

All results verified against official specification:

```
✅ JD-1: Sneha Patel(0.57), Karan Mehta(0.53), Arjun Sharma(0.4)
✅ JD-2: Rahul Gupta(0.81), Ananya Krishnan(0.28), Deepika Rao(0.19)
✅ JD-3: Aditya Kumar(0.67), Priya Nair(0.58), Ananya Krishnan(0.35)
```

---

## 🚀 Getting Started

### Prerequisites
```
Python 3.6 or higher
Windows/Mac/Linux
```

### Installation & Run
```bash
# Clone
git clone https://github.com/YOUR_USERNAME/skillmatch.git
cd skillmatch

# Run GUI
python frontend.py

# Or run CLI
python main.py
```

That's it! No `pip install` needed.

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- Created: May 2025
- Status: ✅ Production Ready

---

## 🙏 Acknowledgments

- Built for **Redrob AI Campus Hackathon 2025**
- TF-IDF algorithm reference: Classic information retrieval
- Cosine similarity: Linear algebra fundamentals

---

## 📞 Support

- 📖 Read `START_HERE.md` for quick help
- 🎨 Check `FRONTEND_USER_GUIDE.md` for GUI instructions
- 🔬 See `INTERVIEW_GUIDE.md` for algorithm details

---

## ✨ Highlights

**Why SkillMatch?**

1. **No Dependencies** - Pure Python standard library
2. **Beautiful GUI** - Professional Tkinter interface
3. **Accurate Matching** - Manual TF-IDF implementation
4. **Well Documented** - 4 comprehensive guides
5. **Production Ready** - Tested and verified
6. **Easy to Use** - One-click analysis

---

**⭐ If you find this useful, please star the repository!**

---

*Built with ❤️ for the Redrob AI Campus Hackathon*
