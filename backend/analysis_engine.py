import os
import google.generativeai as genai
from textblob import TextBlob

# Configure Gemini API client hook
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY"))

class StrategicAnalysisEngine:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def generate_swot_pestel(self, company: str, industry: str) -> dict:
        """Generates clear structured SWOT and PESTEL factors via generative AI."""
        prompt = f"""
        Perform a thorough strategic business analysis for '{company}' operating in the '{industry}' industry.
        Provide the output strictly in the following format with plain text bullet points separated by semi-colons:
        STRENGTHS: [point1; point2]
        WEAKNESSES: [point1; point2]
        OPPORTUNITIES: [point1; point2]
        THREATS: [point1; point2]
        POLITICAL: [point1; point2]
        ECONOMIC: [point1; point2]
        SOCIAL: [point1; point2]
        TECHNOLOGICAL: [point1; point2]
        ENVIRONMENTAL: [point1; point2]
        LEGAL: [point1; point2]
        """
        try:
            response = self.model.generate_content(prompt)
            return self._parse_response(response.text)
        except Exception:
            # Fallback mock analytical model if the API key is not active
            return self._get_mock_data(company, industry)

    def calculate_risk_profile(self, analysis_dict: dict) -> dict:
        """Evaluates textual parameters to compute corporate threat and opportunity scores."""
        all_text = " ".join([" ".join(v) for v in analysis_dict.values()])
        blob = TextBlob(all_text)
        polarity = blob.sentiment.polarity  # Ranges from -1.0 (High Risk) to 1.0 (High Opportunity)
        
        # Calculate mock weighted risk indices for visualization mapping
        opportunity_score = round((polarity + 1.0) * 50, 1)
        risk_score = round(100 - opportunity_score, 1)
        
        return {
            "opportunity_index": opportunity_score,
            "risk_index": risk_score,
            "strategic_outlook": "Growth-Oriented" if polarity > 0.1 else "Defensive/Cautionary"
        }

    def _parse_response(self, text: str) -> dict:
        lines = text.strip().split('\n')
        result = {}
        for line in lines:
            if ":" in line:
                key, val = line.split(":", 1)
                clean_val = val.replace("[", "").replace("]", "").strip()
                result[key.strip().lower()] = [p.strip() for p in clean_val.split(";") if p.strip()]
        return result

    def _get_mock_data(self, company: str, industry: str) -> dict:
        return {
            "strengths": [f"Established brand authority in {industry}", "Strong proprietary technology infrastructure", "Scalable operational model"],
            "weaknesses": ["High dependency on specific regional supply channels", "Capital intensive R&D requirements"],
            "opportunities": ["Expansion into adjacent digital edge markets", "Strategic partnerships to lower customer acquisition costs"],
            "threats": ["Evolving regulatory compliance constraints", "Disruptive market entry from lean startup competitors"],
            "political": ["Changing trade policies affecting cross-border resource transfers"],
            "economic": ["Inflationary pressures impacting net margins"],
            "social": ["Shift in target demographic consumer behavior metrics"],
            "technological": ["Rapid acceleration of open-source automation framework baselines"],
            "environmental": ["Increasing carbon footprint taxation benchmarks"],
            "legal": ["Stricter cross-border data privacy and compliance guidelines"]
        }