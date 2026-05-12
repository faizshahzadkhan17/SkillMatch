"""
Constants for Resume Matching Engine.
Includes datasets, skill aliases, and configuration.
"""

# ============================================================================
# RESUMES DATASET
# ============================================================================

RESUMES = [
    {
        "id": "01",
        "name": "Arjun Sharma",
        "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"
    },
    {
        "id": "02",
        "name": "Priya Nair",
        "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"
    },
    {
        "id": "03",
        "name": "Rahul Gupta",
        "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"
    },
    {
        "id": "04",
        "name": "Sneha Patel",
        "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"
    },
    {
        "id": "05",
        "name": "Vikram Singh",
        "skills": "C++, Algoritms, Data Structure, competitive programming, python"
    },
    {
        "id": "06",
        "name": "Ananya Krishnan",
        "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"
    },
    {
        "id": "07",
        "name": "Karan Mehta",
        "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"
    },
    {
        "id": "08",
        "name": "Deepika Rao",
        "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"
    },
    {
        "id": "09",
        "name": "Aditya Kumar",
        "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"
    },
    {
        "id": "10",
        "name": "Meera Iyer",
        "skills": "python, R, statistics, ML, regression, clustering, Power-BI"
    }
]

# ============================================================================
# JOB DESCRIPTIONS DATASET
# ============================================================================

JOBS = [
    {
        "id": "JD-1",
        "company": "Kakao",
        "role": "ML Engineer",
        "required_skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization",
        "preferred_skills": "NLP, BERT, Feature Engineering, Statistics"
    },
    {
        "id": "JD-2",
        "company": "Naver",
        "role": "Backend Engineer",
        "required_skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes",
        "preferred_skills": "REST API, CI/CD, Redis"
    },
    {
        "id": "JD-3",
        "company": "Line",
        "role": "Frontend Engineer",
        "required_skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS",
        "preferred_skills": "Node.js, GraphQL, Redux, Jest, AWS"
    }
]

# ============================================================================
# SKILL ALIASES
# EXACTLY AS PROVIDED IN OFFICIAL REDROB PDF - DO NOT MODIFY
# Maps variations to canonical skill names with underscores
# ============================================================================

SKILL_ALIASES = {
    # Languages
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    
    # ML / Data
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "featureengineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    
    # Web — Frontend
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    
    # Web — Backend
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    
    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    
    # Mobile
    "android": "android",
    "firebase": "firebase",
    
    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "competitiveprogramming": "competitive_programming",
    
    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

# ============================================================================
# Configuration Constants
# ============================================================================

TOTAL_RESUMES = len(RESUMES)  # Should be 10
NUM_TOP_CANDIDATES = 3  # Return top 3 candidates per JD
DECIMAL_PLACES = 2  # Round scores to 2 decimal places
