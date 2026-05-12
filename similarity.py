"""
Cosine similarity calculation module.
Implements manual cosine similarity using exact formula.

Formula:
--------

Cosine Similarity = (A · B) / (|A| × |B|)

Where:
- A = Resume TF-IDF vector
- B = JD binary vector
- A · B = dot product
- |A| = Euclidean norm of A
- |B| = Euclidean norm of B

Edge cases:
- If both vectors are zero: similarity = 0
- If one vector is zero: similarity = 0
"""

from typing import List


def dot_product(vector_a: List[float], vector_b: List[float]) -> float:
    """
    Calculate dot product of two vectors.
    
    A · B = sum(A[i] * B[i] for all i)
    
    Args:
        vector_a: First vector
        vector_b: Second vector
        
    Returns:
        Dot product (scalar)
    """
    result = sum(a * b for a, b in zip(vector_a, vector_b))
    return result


def magnitude(vector: List[float]) -> float:
    """
    Calculate Euclidean norm (magnitude) of a vector.
    
    |V| = sqrt(sum(V[i]^2 for all i))
    
    Args:
        vector: Input vector
        
    Returns:
        Euclidean norm
    """
    sum_of_squares = sum(x * x for x in vector)
    norm = sum_of_squares ** 0.5  # Square root
    return norm


def cosine_similarity(vector_a: List[float], vector_b: List[float]) -> float:
    """
    Calculate cosine similarity between two vectors.
    
    Formula: Cosine(A, B) = (A · B) / (|A| × |B|)
    
    Edge cases:
    - If both vectors are zero: return 0 (no similarity)
    - If one vector is zero: return 0 (no similarity)
    
    Args:
        vector_a: First vector (resume TF-IDF)
        vector_b: Second vector (JD binary)
        
    Returns:
        Cosine similarity score (0 to 1)
    """
    # Calculate dot product
    dp = dot_product(vector_a, vector_b)
    
    # Calculate magnitudes
    mag_a = magnitude(vector_a)
    mag_b = magnitude(vector_b)
    
    # Avoid division by zero
    denominator = mag_a * mag_b
    
    if denominator == 0:
        # At least one vector is zero
        return 0.0
    
    # Calculate cosine similarity
    similarity = dp / denominator
    
    return similarity


def calculate_similarity_scores(
    resume_id: str,
    tfidf_vector: List[float],
    jd_vectors: dict,
    job_ids: List[str]
) -> dict:
    """
    Calculate similarity scores between one resume and all JDs.
    
    Args:
        resume_id: ID of resume
        tfidf_vector: TF-IDF vector for this resume
        jd_vectors: Dict mapping jd_id to binary vector
        job_ids: List of job IDs
        
    Returns:
        Dict mapping job_id to similarity score
    """
    scores = {}
    
    for job_id in job_ids:
        jd_vector = jd_vectors[job_id]
        similarity = cosine_similarity(tfidf_vector, jd_vector)
        scores[job_id] = similarity
    
    return scores
