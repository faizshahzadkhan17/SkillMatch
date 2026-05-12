"""
Preprocessing module for resume skill normalization.
Handles:
1. Lowercasing
2. Comma splitting
3. Whitespace trimming
4. Multi-word phrase matching
5. Alias mapping
6. Unknown token removal
7. Deduplication
"""

import re
from typing import List, Set, Dict
from constants import SKILL_ALIASES

# ============================================================================
# Multi-word Phrases to check BEFORE token-level matching
# These are canonical phrases that should not be broken apart
# ============================================================================

MULTI_WORD_PHRASES = {
    "machine learning",
    "deep learning",
    "feature engineering",
    "competitive programming",
    "data visualization",
    "data structure",
    "rest api",
    "spring boot",
    "natural language processing",
    "power bi",
    "html/css",
    "ui/ux",
    "ci/cd",
    "amazon web services",
    "scikit-learn",
}


def normalize_skills_string(skills_text: str) -> str:
    """
    Convert skills text to lowercase for consistent processing.
    
    Args:
        skills_text: Raw skills string from resume or JD
        
    Returns:
        Normalized lowercase string
    """
    return skills_text.lower()


def split_skills(normalized_text: str) -> List[str]:
    """
    Split skills by comma and strip whitespace.
    
    Args:
        normalized_text: Lowercased skills string
        
    Returns:
        List of cleaned skill tokens
    """
    # Split by comma
    tokens = normalized_text.split(",")
    
    # Strip whitespace from each token
    tokens = [token.strip() for token in tokens]
    
    # Remove empty strings
    tokens = [token for token in tokens if token]
    
    return tokens


def extract_multi_word_phrases(tokens: List[str]) -> tuple:
    """
    Extract multi-word phrases from token list.
    
    This function identifies phrases like "machine learning", "feature engineering"
    that span multiple tokens and replaces them with unified tokens.
    
    Args:
        tokens: List of individual skill tokens
        
    Returns:
        Tuple of (processed_tokens, extracted_phrases)
        - processed_tokens: Tokens with phrases removed
        - extracted_phrases: List of identified multi-word phrases
    """
    # Join all tokens to search for phrases
    full_text = " ".join(tokens)
    extracted_phrases = []
    
    # Check for multi-word phrases (sorted by length descending for greedy matching)
    sorted_phrases = sorted(MULTI_WORD_PHRASES, key=len, reverse=True)
    
    for phrase in sorted_phrases:
        if phrase in full_text:
            extracted_phrases.append(phrase)
            # Replace phrase with placeholder to avoid re-matching parts
            full_text = full_text.replace(phrase, f"PHRASE_{len(extracted_phrases)-1}")
    
    # Now process remaining tokens
    # Split by spaces and reconstruct
    remaining_parts = full_text.split()
    processed = []
    
    for part in remaining_parts:
        if part.startswith("PHRASE_"):
            # This is a multi-word phrase marker
            idx = int(part.split("_")[1])
            processed.append(extracted_phrases[idx])
        elif part:  # Non-empty, non-phrase token
            processed.append(part)
    
    return processed, extracted_phrases


def normalize_aliases(tokens: List[str]) -> List[str]:
    """
    Map token variations to canonical skill names using SKILL_ALIASES.
    Removes tokens not present in SKILL_ALIASES (unknowns).
    
    Args:
        tokens: List of skill tokens
        
    Returns:
        List of canonically-named skills
        Unknown tokens are discarded.
    """
    canonical_skills = []
    
    for token in tokens:
        # Look up token in aliases
        if token in SKILL_ALIASES:
            canonical = SKILL_ALIASES[token]
            canonical_skills.append(canonical)
        # else: token not in aliases, so discard it
    
    return canonical_skills


def deduplicate_skills(skills: List[str]) -> Set[str]:
    """
    Remove duplicate skills while maintaining deterministic ordering.
    
    Args:
        skills: List of canonical skill names (may contain duplicates)
        
    Returns:
        Set of unique skills
    """
    return set(skills)


def preprocess_resume_skills(skills_text: str) -> List[str]:
    """
    Complete preprocessing pipeline for resume skills.
    
    Pipeline:
    1. Normalize to lowercase
    2. Split by commas
    3. Extract multi-word phrases
    4. Map to canonical names via aliases
    5. Deduplicate
    6. Return sorted list
    
    Args:
        skills_text: Raw skills string from resume
        
    Returns:
        List of processed, deduplicated, canonical skill names (sorted)
    """
    # Step 1: Normalize to lowercase
    normalized = normalize_skills_string(skills_text)
    
    # Step 2: Split by commas
    tokens = split_skills(normalized)
    
    # Step 3: Extract and handle multi-word phrases
    tokens, phrases = extract_multi_word_phrases(tokens)
    
    # Step 4: Map to canonical names (removes unknowns)
    canonical_skills = normalize_aliases(tokens)
    
    # Step 5: Deduplicate
    unique_skills = deduplicate_skills(canonical_skills)
    
    # Step 6: Sort for deterministic ordering
    sorted_skills = sorted(list(unique_skills))
    
    return sorted_skills


def preprocess_jd_skills(skills_text: str) -> List[str]:
    """
    Complete preprocessing pipeline for JD skills.
    Uses same normalization as resumes for consistency.
    
    Args:
        skills_text: Raw skills string from job description
        
    Returns:
        List of processed, deduplicated, canonical skill names (sorted)
    """
    # Same pipeline as resume processing
    return preprocess_resume_skills(skills_text)


def preprocess_all_resumes(resumes: List[Dict]) -> Dict[str, List[str]]:
    """
    Preprocess skills for all resumes.
    
    Args:
        resumes: List of resume dictionaries with 'id' and 'skills' keys
        
    Returns:
        Dictionary mapping resume_id to list of normalized skills
    """
    resume_skills = {}
    
    for resume in resumes:
        resume_id = resume["id"]
        skills_text = resume["skills"]
        
        # Preprocess skills
        normalized_skills = preprocess_resume_skills(skills_text)
        
        # Store in dictionary
        resume_skills[resume_id] = normalized_skills
    
    return resume_skills


def preprocess_all_jds(jobs: List[Dict]) -> Dict[str, List[str]]:
    """
    Preprocess skills for all job descriptions.
    Combines required and preferred skills.
    
    Args:
        jobs: List of job description dictionaries
        
    Returns:
        Dictionary mapping job_id to list of normalized skills
    """
    jd_skills = {}
    
    for job in jobs:
        job_id = job["id"]
        
        # Combine required and preferred skills
        combined_skills = job["required_skills"] + ", " + job["preferred_skills"]
        
        # Preprocess
        normalized_skills = preprocess_jd_skills(combined_skills)
        
        # Store in dictionary
        jd_skills[job_id] = normalized_skills
    
    return jd_skills
