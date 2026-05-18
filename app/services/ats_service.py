from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from sentence_transformers import SentenceTransformer, util


class ATSService:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    @staticmethod
    def calculate_score(resume_text: str, job_description: str) -> float:
        """Calculate ATS score using CountVectorizer."""
        docs = [resume_text, job_description]
        vectorizer = CountVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(docs)
        similarity = cosine_similarity(matrix)[0][1]
        return round(similarity * 100, 2)

    def calculate_ats_score_advanced(self, resume: str, job_description: str) -> float:
        """Calculate ATS score (0-100) using semantic similarity."""
        try:
            # Encode both texts
            resume_embedding = self.model.encode(resume, convert_to_tensor=True)
            jd_embedding = self.model.encode(job_description, convert_to_tensor=True)

            # Calculate cosine similarity
            similarity = util.pytorch_cos_sim(resume_embedding, jd_embedding)
            score = float(similarity[0][0]) * 100

            return max(0, min(100, score))
        except Exception as e:
            print(f"Error calculating ATS score: {e}")
            return 0.0

    def extract_keywords(self, job_description: str) -> list:
        """Extract important keywords from job description."""
        try:
            sentences = job_description.split('.')
            keywords = set()

            for sentence in sentences:
                words = sentence.split()
                for word in words:
                    if len(word) > 4 and word.isalpha():
                        keywords.add(word.lower())

            return list(keywords)[:30]
        except Exception as e:
            print(f"Error extracting keywords: {e}")
            return []

    def find_missing_keywords(self, resume: str, job_description: str) -> list:
        """Find keywords in JD but missing in resume."""
        resume_lower = resume.lower()
        jd_keywords = self.extract_keywords(job_description)

        missing = []
        for keyword in jd_keywords:
            if keyword.lower() not in resume_lower:
                missing.append(keyword)

        return missing[:20]

    def calculate_keyword_match_score(self, resume: str, job_description: str) -> dict:
        """Calculate keyword matching score."""
        try:
            jd_keywords = set(self.extract_keywords(job_description))
            resume_lower = resume.lower()

            matched = []
            unmatched = []

            for keyword in jd_keywords:
                if keyword.lower() in resume_lower:
                    matched.append(keyword)
                else:
                    unmatched.append(keyword)

            match_score = (len(matched) / len(jd_keywords) * 100) if jd_keywords else 0

            return {
                "match_score": match_score,
                "matched_keywords": matched,
                "unmatched_keywords": unmatched,
                "total_keywords": len(jd_keywords)
            }
        except Exception as e:
            print(f"Error in keyword match: {e}")
            return {"match_score": 0, "matched_keywords": [], "unmatched_keywords": []}

    def predict_callback_probability(self, ats_score: float, keyword_match: dict) -> float:
        """Predict probability of getting callback."""
        keyword_match_pct = keyword_match.get('match_score', 0)

        # Weighted calculation
        ats_weight = 0.6
        keyword_weight = 0.4

        probability = (ats_score * ats_weight + keyword_match_pct * keyword_weight) / 100

        return max(0, min(1, probability))
