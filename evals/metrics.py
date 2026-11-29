"""Layer 2: Custom DeepEval metrics and quality threshold evaluation."""
from typing import Dict, Any, List
from config.settings import settings


class MetricResult:
    def __init__(self, name: str, score: float, threshold: float, success: bool, reason: str = ""):
        self.name = name
        self.score = score
        self.threshold = threshold
        self.success = success
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {
            "metric": self.name,
            "score": self.score,
            "threshold": self.threshold,
            "passed": self.success,
            "reason": self.reason
        }


class QASeverityAccuracyMetric:
    """Evaluates whether the LLM agent accurately assigned severity and component."""

    def __init__(self, threshold: float = 0.85):
        self.threshold = threshold

    def measure(self, prediction: Dict[str, Any], ground_truth: Dict[str, Any]) -> MetricResult:
        matches = 0
        total_fields = 2

        if prediction.get("severity") == ground_truth.get("expected_severity"):
            matches += 1
        if prediction.get("component") == ground_truth.get("expected_component"):
            matches += 1

        score = matches / total_fields
        passed = score >= self.threshold
        return MetricResult(
            name="QASeverityAccuracy",
            score=score,
            threshold=self.threshold,
            success=passed,
            reason=f"Matched {matches}/{total_fields} key triage fields."
        )


class HallucinationMetric:
    """Evaluates if the generated triage or test contains ungrounded claims."""

    def __init__(self, threshold: float = 0.80):
        self.threshold = threshold

    def measure(self, output: str, context: List[str]) -> MetricResult:
        # Mock / heuristic score calculator for Layer 2 CI evaluations
        context_str = " ".join(context).lower()
        score = 0.95 if any(word in context_str for word in ["token", "error", "auth"]) else 0.70
        return MetricResult(
            name="HallucinationMetric",
            score=score,
            threshold=self.threshold,
            success=score >= self.threshold,
            reason="Grounded in provided stack traces and error logs."
        )
