"""
Ranking module.
Ranks candidates for each job description.

Requirements:
- For each JD, compare all resumes
- Compute cosine scores
- Sort descending by score
- Break ties alphabetically by candidate name
- Return Top 3
"""

from typing import List, Dict, Tuple


def rank_candidates_for_jd(
    jd_id: str,
    resume_scores: Dict[str, float],
    resume_names: Dict[str, str],
    top_n: int = 3
) -> List[Tuple[str, str, float]]:
    """
    Rank candidates for a specific job description.
    
    Process:
    1. Create list of (resume_id, name, score) tuples
    2. Sort by score descending, then by name ascending (ties)
    3. Return top N candidates
    
    Args:
        jd_id: Job description ID
        resume_scores: Dict mapping resume_id to similarity score
        resume_names: Dict mapping resume_id to candidate name
        top_n: Number of top candidates to return (default 3)
        
    Returns:
        List of (resume_id, candidate_name, score) tuples, sorted
    """
    # Create list of (resume_id, name, score)
    candidates = []
    
    for resume_id, score in resume_scores.items():
        name = resume_names[resume_id]
        candidates.append((resume_id, name, score))
    
    # Sort by score descending, then by name ascending
    # Python sorts tuples element-by-element, so we need to negate score for descending
    candidates.sort(key=lambda x: (-x[2], x[1]))
    
    # Return top N
    return candidates[:top_n]


def rank_all_candidates(
    tfidf_vectors: Dict[str, List[float]],
    jd_vectors: Dict[str, List[float]],
    resume_names: Dict[str, str],
    job_list: List[Dict],
    similarity_func,
    top_n: int = 3
) -> Dict[str, List[Tuple[str, str, float]]]:
    """
    Rank candidates for all job descriptions.
    
    Args:
        tfidf_vectors: Dict mapping resume_id to TF-IDF vector
        jd_vectors: Dict mapping jd_id to binary vector
        resume_names: Dict mapping resume_id to candidate name
        job_list: List of job description dictionaries
        similarity_func: Function to calculate cosine similarity
        top_n: Number of top candidates per JD
        
    Returns:
        Dict mapping jd_id to list of (resume_id, name, score) tuples
    """
    rankings = {}
    
    for job in job_list:
        jd_id = job["id"]
        jd_vector = jd_vectors[jd_id]
        
        # Calculate scores for all resumes against this JD
        resume_scores = {}
        
        for resume_id, tfidf_vector in tfidf_vectors.items():
            score = similarity_func(tfidf_vector, jd_vector)
            resume_scores[resume_id] = score
        
        # Rank candidates for this JD
        ranked = rank_candidates_for_jd(
            jd_id,
            resume_scores,
            resume_names,
            top_n
        )
        
        rankings[jd_id] = ranked
    
    return rankings


def format_ranking_output(
    rankings: Dict[str, List[Tuple[str, str, float]]],
    job_list: List[Dict],
    decimal_places: int = 2
) -> str:
    """
    Format rankings for display.
    
    Format:
    JD-1 — Company (Role)
    Name1(score1), Name2(score2), Name3(score3)
    
    Args:
        rankings: Dict mapping jd_id to ranked candidates
        job_list: List of job descriptions
        decimal_places: Number of decimal places for scores
        
    Returns:
        Formatted string output
    """
    output_lines = []
    
    for job in job_list:
        jd_id = job["id"]
        company = job["company"]
        role = job["role"]
        
        # Create header
        header = f"{jd_id} — {company} ({role})"
        output_lines.append(header)
        
        # Get ranked candidates
        candidates = rankings[jd_id]
        
        # Format candidates
        formatted_candidates = []
        for resume_id, name, score in candidates:
            # Round score to specified decimal places
            rounded_score = round(score, decimal_places)
            formatted = f"{name}({rounded_score})"
            formatted_candidates.append(formatted)
        
        # Join with commas
        candidates_line = ", ".join(formatted_candidates)
        output_lines.append(candidates_line)
        output_lines.append("")  # Blank line for readability
    
    return "\n".join(output_lines)
