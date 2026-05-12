"""
JD binary vector construction module.
Creates binary vectors for job descriptions over the shared vocabulary.

Binary Vector:
- If skill exists in JD: 1
- If skill not in JD: 0
"""

from typing import List, Dict


def create_jd_binary_vectors(
    jd_skills: Dict[str, List[str]],
    vocabulary: List[str]
) -> Dict[str, List[float]]:
    """
    Create binary vectors for each job description.
    
    Process:
    1. For each JD, create a vector with length = vocabulary size
    2. For each skill in vocabulary:
       - If skill is in JD: set value to 1
       - Otherwise: set value to 0
    
    Args:
        jd_skills: Dict mapping jd_id to list of skills
        vocabulary: Alphabetically sorted vocabulary
        
    Returns:
        Dict mapping jd_id to binary vector (list of 0s and 1s)
    """
    jd_vectors = {}
    
    for jd_id, skills in jd_skills.items():
        # Convert skills to set for O(1) lookup
        skill_set = set(skills)
        
        # Create binary vector
        vector = []
        for skill in vocabulary:
            if skill in skill_set:
                vector.append(1.0)
            else:
                vector.append(0.0)
        
        jd_vectors[jd_id] = vector
    
    return jd_vectors
