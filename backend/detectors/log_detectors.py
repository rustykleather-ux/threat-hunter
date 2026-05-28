class LogDetector:

    def analyze(self, log_entries: list[str], log_type: str = "syslog") -> list[dict]:
        findings = []
        findings.extend(self._detect_brute_force(log_entries))
        return findings

    def _detect_brute_force(self, entries: list[str]) -> list[dict]:
        findings = []
        return findings