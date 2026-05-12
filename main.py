"""
Resume Matching Engine - Main Module
Complete orchestration of the resume matching pipeline.

Pipeline:
1. Preprocessing: Normalize and deduplicate resume skills
2. Vocabulary: Build shared vocabulary from resume skills
3. TF-IDF: Calculate term frequencies and inverse document frequencies
4. JD Vectors: Create binary vectors for job descriptions
5. Cosine Similarity: Calculate similarity between resumes and JDs
6. Ranking: Rank candidates and output results
"""

import sys
from typing import Dict, List, Tuple

# Import constants and data
from constants import RESUMES, JOBS, TOTAL_RESUMES, NUM_TOP_CANDIDATES, DECIMAL_PLACES

# Import modules
from preprocessing import preprocess_all_resumes, preprocess_all_jds
from utils import build_vocabulary, create_skill_to_index_map
from tfidf import (
    calculate_document_frequencies,
    calculate_idf_values,
    calculate_tfidf_vectors
)
from jd_vectors import create_jd_binary_vectors
from similarity import cosine_similarity
from ranking import rank_all_candidates, format_ranking_output


def print_section(title: str) -> None:
    """Print formatted section header."""
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80)


def print_resume_skills(resume_skills: Dict[str, List[str]]) -> None:
    """Print normalized skills for each resume."""
    print_section("STAGE 1: NORMALIZED RESUME SKILLS")
    
    for resume_id in sorted(resume_skills.keys()):
        # Get resume name
        resume = next(r for r in RESUMES if r["id"] == resume_id)
        name = resume["name"]
        skills = resume_skills[resume_id]
        
        print(f"\n{resume_id} - {name}:")
        print(f"  Skills ({len(skills)}): {', '.join(skills)}")


def print_jd_skills(jd_skills: Dict[str, List[str]]) -> None:
    """Print normalized skills for each JD."""
    print_section("JD NORMALIZED SKILLS")
    
    for jd_id in sorted(jd_skills.keys()):
        # Get JD info
        job = next(j for j in JOBS if j["id"] == jd_id)
        company = job["company"]
        role = job["role"]
        skills = jd_skills[jd_id]
        
        print(f"\n{jd_id} - {company} ({role}):")
        print(f"  Skills ({len(skills)}): {', '.join(skills)}")


def print_vocabulary(vocabulary: List[str]) -> None:
    """Print shared vocabulary."""
    print_section("STAGE 2: SHARED VOCABULARY")
    print(f"\nTotal unique skills: {len(vocabulary)}")
    print(f"\nVocabulary (alphabetically sorted):")
    
    # Print in columns for readability
    skills_per_line = 4
    for i in range(0, len(vocabulary), skills_per_line):
        chunk = vocabulary[i:i+skills_per_line]
        print(f"  {', '.join(chunk)}")


def print_document_frequencies(df: Dict[str, int], vocabulary: List[str]) -> None:
    """Print document frequencies for all skills."""
    print_section("STAGE 3: DOCUMENT FREQUENCIES")
    print(f"\ndf(skill) = number of resumes containing skill:")
    
    for skill in vocabulary:
        freq = df.get(skill, 0)
        print(f"  {skill:30s}: {freq}")


def print_idf_values(idf: Dict[str, float], vocabulary: List[str]) -> None:
    """Print IDF values for all skills."""
    print_section("STAGE 4: IDF VALUES")
    print(f"\nIDF(skill) = ln(10 / df(skill)):")
    
    for skill in vocabulary:
        idf_val = idf.get(skill, 0)
        print(f"  {skill:30s}: {idf_val:.4f}")


def print_tfidf_vectors(tfidf_vectors: Dict[str, List[float]], vocabulary: List[str]) -> None:
    """Print TF-IDF vectors for all resumes."""
    print_section("STAGE 5: TF-IDF VECTORS")
    
    for resume_id in sorted(tfidf_vectors.keys()):
        resume = next(r for r in RESUMES if r["id"] == resume_id)
        name = resume["name"]
        vector = tfidf_vectors[resume_id]
        
        print(f"\n{resume_id} - {name}:")
        print(f"  Vector (length={len(vector)}):")
        
        # Print non-zero values
        non_zero = [(vocabulary[i], vector[i]) for i in range(len(vector)) if vector[i] > 0]
        for skill, value in non_zero:
            print(f"    {skill:30s}: {value:.6f}")


def print_jd_binary_vectors(jd_vectors: Dict[str, List[float]], vocabulary: List[str]) -> None:
    """Print binary vectors for all JDs."""
    print_section("STAGE 6: JD BINARY VECTORS")
    
    for jd_id in sorted(jd_vectors.keys()):
        job = next(j for j in JOBS if j["id"] == jd_id)
        company = job["company"]
        role = job["role"]
        vector = jd_vectors[jd_id]
        
        print(f"\n{jd_id} - {company} ({role}):")
        print(f"  Vector (length={len(vector)}):")
        
        # Print 1s
        ones = [vocabulary[i] for i in range(len(vector)) if vector[i] > 0]
        print(f"  Present skills: {', '.join(ones)}")


def print_similarity_scores(
    resume_id: str,
    name: str,
    scores: Dict[str, float]
) -> None:
    """Print similarity scores for a resume against all JDs."""
    print(f"{resume_id} - {name}:")
    for jd_id in sorted(scores.keys()):
        score = scores[jd_id]
        print(f"  {jd_id}: {score:.6f}")


def print_all_similarity_scores(
    tfidf_vectors: Dict[str, List[float]],
    jd_vectors: Dict[str, List[float]]
) -> None:
    """Print all similarity scores."""
    print_section("STAGE 7: COSINE SIMILARITY SCORES (All Resumes vs All JDs)")
    
    for resume_id in sorted(tfidf_vectors.keys()):
        resume = next(r for r in RESUMES if r["id"] == resume_id)
        name = resume["name"]
        
        scores = {}
        for jd_id in sorted(jd_vectors.keys()):
            score = cosine_similarity(tfidf_vectors[resume_id], jd_vectors[jd_id])
            scores[jd_id] = score
        
        print()
        print_similarity_scores(resume_id, name, scores)


def print_final_rankings(rankings: Dict[str, List[Tuple[str, str, float]]]) -> None:
    """Print final rankings."""
    print_section("STAGE 8: FINAL RANKINGS (TOP 3 CANDIDATES PER JD)")
    
    for jd_id in sorted(rankings.keys()):
        job = next(j for j in JOBS if j["id"] == jd_id)
        company = job["company"]
        role = job["role"]
        
        print(f"\n{jd_id} — {company} ({role})")
        
        candidates = rankings[jd_id]
        for rank, (resume_id, name, score) in enumerate(candidates, 1):
            rounded_score = round(score, DECIMAL_PLACES)
            print(f"  {rank}. {name:20s} ({rounded_score})")


def main() -> None:
    """Execute complete resume matching pipeline."""
    
    print("\n" + "=" * 80)
    print(" RESUME MATCHING ENGINE - COMPLETE PIPELINE")
    print("=" * 80)
    
    # ========================================================================
    # STAGE 1: PREPROCESSING
    # ========================================================================
    print("\n[PROCESSING RESUMES AND JOB DESCRIPTIONS]")
    
    resume_skills = preprocess_all_resumes(RESUMES)
    jd_skills = preprocess_all_jds(JOBS)
    
    print_resume_skills(resume_skills)
    print_jd_skills(jd_skills)
    
    # ========================================================================
    # STAGE 2: BUILD VOCABULARY
    # ========================================================================
    print("\n[BUILDING SHARED VOCABULARY FROM RESUME SKILLS]")
    
    vocabulary = build_vocabulary(resume_skills)
    skill_to_index = create_skill_to_index_map(vocabulary)
    
    print_vocabulary(vocabulary)
    
    # ========================================================================
    # STAGE 3: CALCULATE DOCUMENT FREQUENCIES AND IDF
    # ========================================================================
    print("\n[CALCULATING TF-IDF COMPONENTS]")
    
    df = calculate_document_frequencies(resume_skills)
    idf = calculate_idf_values(vocabulary, df, TOTAL_RESUMES)
    
    print_document_frequencies(df, vocabulary)
    print_idf_values(idf, vocabulary)
    
    # ========================================================================
    # STAGE 4: CALCULATE TF-IDF VECTORS FOR RESUMES
    # ========================================================================
    print("\n[CALCULATING TF-IDF VECTORS FOR RESUMES]")
    
    tfidf_vectors = calculate_tfidf_vectors(resume_skills, vocabulary, idf)
    
    print_tfidf_vectors(tfidf_vectors, vocabulary)
    
    # ========================================================================
    # STAGE 5: CREATE BINARY VECTORS FOR JDS
    # ========================================================================
    print("\n[CREATING BINARY VECTORS FOR JDS]")
    
    jd_vectors = create_jd_binary_vectors(jd_skills, vocabulary)
    
    print_jd_binary_vectors(jd_vectors, vocabulary)
    
    # ========================================================================
    # STAGE 6: CALCULATE COSINE SIMILARITY SCORES
    # ========================================================================
    print("\n[CALCULATING COSINE SIMILARITY SCORES]")
    
    print_all_similarity_scores(tfidf_vectors, jd_vectors)
    
    # ========================================================================
    # STAGE 7: RANK CANDIDATES
    # ========================================================================
    print("\n[RANKING CANDIDATES]")
    
    # Create mapping of resume_id to name
    resume_names = {resume["id"]: resume["name"] for resume in RESUMES}
    
    # Rank all candidates
    rankings = rank_all_candidates(
        tfidf_vectors,
        jd_vectors,
        resume_names,
        JOBS,
        cosine_similarity,
        NUM_TOP_CANDIDATES
    )
    
    print_final_rankings(rankings)
    
    # ========================================================================
    # FINAL OUTPUT
    # ========================================================================
    print_section("FINAL RESULTS")
    
    output = format_ranking_output(rankings, JOBS, DECIMAL_PLACES)
    print(f"\n{output}")
    
    print("\n" + "=" * 80)
    print(" PIPELINE COMPLETE")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
