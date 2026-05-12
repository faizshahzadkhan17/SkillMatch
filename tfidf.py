"""
TF-IDF calculation module.
Implements manual TF-IDF using exact formulas from problem statement.

Formulas:
--------

TF (Term Frequency):
    After deduplication, each skill in a resume gets equal weight.
    TF(skill, resume) = 1 / N
    Where N = total unique skills in resume

IDF (Inverse Document Frequency):
    IDF(skill) = ln(10 / df(skill))
    Where:
    - df(skill) = number of resumes containing the skill
    - Total resumes = 10
    - Use natural logarithm (math.log)
    - NO smoothing

TF-IDF:
    TF-IDF(skill, resume) = TF(skill, resume) × IDF(skill)
"""

import math
from typing import List, Dict, Tuple


def calculate_document_frequencies(resume_skills: Dict[str, List[str]]) -> Dict[str, int]:
    """
    Calculate document frequency for each skill.
    
    Document frequency = number of resumes containing that skill.
    
    Args:
        resume_skills: Dict mapping resume_id to list of skills
        
    Returns:
        Dict mapping skill to document frequency count
    """
    df = {}
    
    for resume_id, skills in resume_skills.items():
        # Get unique skills for this resume (should already be unique from preprocessing)
        unique_skills = set(skills)
        
        # For each skill, increment its document frequency
        for skill in unique_skills:
            df[skill] = df.get(skill, 0) + 1
    
    return df


def calculate_idf_values(
    vocabulary: List[str],
    df: Dict[str, int],
    total_resumes: int = 10
) -> Dict[str, float]:
    """
    Calculate IDF (Inverse Document Frequency) for each skill.
    
    Formula: IDF(skill) = ln(total_resumes / df(skill))
    
    Args:
        vocabulary: List of all skills in vocabulary
        df: Dictionary of document frequencies
        total_resumes: Total number of resumes (default 10)
        
    Returns:
        Dict mapping skill to IDF value
    """
    idf = {}
    
    for skill in vocabulary:
        # Get document frequency (default 1 if not found)
        df_value = df.get(skill, 1)
        
        # Calculate IDF using natural logarithm
        # IDF = ln(total_resumes / df(skill))
        idf_value = math.log(total_resumes / df_value)
        
        idf[skill] = idf_value
    
    return idf


def calculate_tf_values(resume_skills: Dict[str, List[str]]) -> Dict[str, Dict[str, float]]:
    """
    Calculate TF (Term Frequency) for each skill in each resume.
    
    Formula: TF(skill, resume) = 1 / N
    Where N = total unique skills in resume
    
    Args:
        resume_skills: Dict mapping resume_id to list of skills
        
    Returns:
        Dict mapping resume_id to dict of skill -> TF value
    """
    tf = {}
    
    for resume_id, skills in resume_skills.items():
        # Total unique skills in this resume
        N = len(skills)  # Already deduplicated in preprocessing
        
        # TF for each skill is 1/N
        resume_tf = {}
        for skill in skills:
            resume_tf[skill] = 1.0 / N
        
        tf[resume_id] = resume_tf
    
    return tf


def calculate_tfidf_vectors(
    resume_skills: Dict[str, List[str]],
    vocabulary: List[str],
    idf: Dict[str, float]
) -> Dict[str, List[float]]:
    """
    Calculate TF-IDF vector for each resume.
    
    Process:
    1. For each resume, create a vector with length = vocabulary size
    2. For each skill in vocabulary:
       - If skill is in resume: TF-IDF = TF(skill, resume) × IDF(skill)
       - Otherwise: TF-IDF = 0
    
    Args:
        resume_skills: Dict mapping resume_id to list of skills
        vocabulary: Alphabetically sorted vocabulary
        idf: Dict mapping skill to IDF value
        
    Returns:
        Dict mapping resume_id to TF-IDF vector (list of floats)
    """
    # First calculate TF values
    tf = calculate_tf_values(resume_skills)
    
    # Create vectors for each resume
    tfidf_vectors = {}
    
    for resume_id, skills in resume_skills.items():
        # Get TF values for this resume
        resume_tf = tf[resume_id]
        
        # Create vector
        vector = []
        for skill in vocabulary:
            if skill in resume_tf:
                # Skill is in this resume
                tf_value = resume_tf[skill]
                idf_value = idf[skill]
                tfidf = tf_value * idf_value
            else:
                # Skill not in this resume
                tfidf = 0.0
            
            vector.append(tfidf)
        
        tfidf_vectors[resume_id] = vector
    
    return tfidf_vectors
