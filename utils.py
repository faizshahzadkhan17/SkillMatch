"""
Vocabulary building module.
Creates a shared vocabulary from normalized resume skills.

Requirements:
- Unique skills only
- Alphabetically sorted
- Deterministic ordering
- Built ONLY from resume skills (not JD skills)
"""

from typing import List, Dict, Set


def build_vocabulary(resume_skills: Dict[str, List[str]]) -> List[str]:
    """
    Build shared vocabulary from all resume skills.
    
    Process:
    1. Collect all unique skills from all resumes
    2. Sort alphabetically
    3. Return as list (deterministic order)
    
    Args:
        resume_skills: Dict mapping resume_id to list of skills
        
    Returns:
        Alphabetically sorted list of unique skills
    """
    # Collect all unique skills
    all_skills: Set[str] = set()
    
    for resume_id, skills in resume_skills.items():
        # Add all skills from this resume to the set
        all_skills.update(skills)
    
    # Convert to sorted list (deterministic alphabetical ordering)
    vocabulary = sorted(list(all_skills))
    
    return vocabulary


def create_skill_to_index_map(vocabulary: List[str]) -> Dict[str, int]:
    """
    Create mapping from skill to vocabulary index.
    Used for vector construction.
    
    Args:
        vocabulary: List of skills in order
        
    Returns:
        Dictionary mapping skill name to index
    """
    skill_to_index = {skill: idx for idx, skill in enumerate(vocabulary)}
    return skill_to_index
