"""Deterministic and explainable keyword-coverage analysis."""
from pathlib import Path
import re
from app.core.config import get_settings


class AnalysisService:
    def __init__(self, skills_file: str | None = None) -> None:
        self.skills_file = Path(skills_file or get_settings().skills_file)

    def _load_skills(self) -> dict[str, int]:
        if not self.skills_file.exists():
            raise RuntimeError(f"Skills configuration was not found: {self.skills_file}")
        skills: dict[str, int] = {}
        for line_number, raw_line in enumerate(self.skills_file.read_text(encoding="utf-8").splitlines(), 1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                name, weight_text = line.rsplit(",", 1)
                name, weight = name.strip().lower(), int(weight_text.strip())
                if not name or weight < 0:
                    raise ValueError
                skills[name] = weight
            except ValueError as exc:
                raise RuntimeError(f"Invalid skills.txt entry on line {line_number}.") from exc
        if not skills or sum(skills.values()) <= 0:
            raise RuntimeError("Skills configuration is empty or has no positive weights.")
        return skills

    @staticmethod
    def _contains_skill(text: str, skill: str) -> bool:
        escaped = re.escape(skill).replace(r"\ ", r"\s+")
        return re.search(rf"(?<![a-z0-9]){escaped}(?![a-z0-9])", text, flags=re.IGNORECASE) is not None

    def analyze(self, resume_text: str) -> dict:
        skills = self._load_skills()
        normalized_text = " ".join(resume_text.lower().split())
        matched = [{"skill": name, "weight": weight} for name, weight in skills.items()
                   if self._contains_skill(normalized_text, name)]
        missing = [{"skill": name, "weight": weight} for name, weight in skills.items()
                   if not self._contains_skill(normalized_text, name)]
        matched_weight = sum(item["weight"] for item in matched)
        total_weight = sum(skills.values())
        score = round((matched_weight / total_weight) * 100)
        return {"coverage_score": max(0, min(100, score)), "matched_skills": matched, "missing_skills": missing}
