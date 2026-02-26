"""
ISO/IEC 5338 Compliance Reporter.

ISO/IEC 5338 defines AI system lifecycle processes.
TIBET provides the provenance layer that ISO 5338 requires
but doesn't define HOW to implement.

This is the bridge (pun intended) between the standard and reality.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..router import TimeRouter


class ISO5338Reporter:
    """
    Generate ISO 5338-aligned lifecycle reports.

    ISO 5338 requires:
    - Data lineage tracking → TIBET ERIN
    - Dependency management → TIBET ERAAN
    - Environment documentation → TIBET EROMHEEN
    - Intent documentation → TIBET ERACHTER
    - Provenance verification → TIBET content_hash

    The Y2K38 bridge is a concrete example: AI/automated systems
    that depend on correct timestamps need provenance of their
    time source translations.
    """

    def __init__(self, router: "TimeRouter"):
        self.router = router

    def data_lineage_report(self) -> dict[str, Any]:
        """
        ISO 5338 §7.2: Data management process.

        Shows how timestamp data flows through the bridge
        with full provenance at each step.
        """
        devices = []
        for device_id in self.router.devices:
            bridge = self.router._bridges[device_id]
            stats = bridge.stats
            devices.append({
                "source_device": device_id,
                "data_type": "timestamp",
                "input_format": stats["format"],
                "input_bits": stats["clock_bits"],
                "output_format": "unix_64bit",
                "output_bits": 64,
                "transformation": "Y2K38 time bridge translation",
                "provenance": "TIBET token per translation",
                "translations_tracked": stats["translations"],
            })

        return {
            "report_type": "ISO 5338 Data Lineage - Time Translation Pipeline",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "standard_reference": "ISO/IEC 5338:2023 §7.2 Data Management",
            "network_id": self.router.network_id,
            "lineage_chain": {
                "source": "Legacy 32-bit device clock",
                "transformation": "tibet-y2k38 TimeBridge",
                "sink": "64-bit UTC timestamp",
                "provenance_protocol": "TIBET (draft-vandemeent-tibet-provenance-00)",
                "identity_protocol": "JIS (draft-vandemeent-jis-identity-00)",
            },
            "devices": devices,
        }

    def lifecycle_report(self) -> dict[str, Any]:
        """
        ISO 5338 §6: AI system lifecycle overview.

        Maps the Y2K38 bridge components to ISO 5338 lifecycle stages.
        """
        return {
            "report_type": "ISO 5338 AI System Lifecycle - Y2K38 Bridge",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "standard_reference": "ISO/IEC 5338:2023 §6 System Lifecycle",
            "system": "tibet-y2k38 Time Bridge",
            "lifecycle_mapping": {
                "concept": "32-bit epoch overflow mitigation via software router",
                "development": {
                    "provenance_protocol": "TIBET",
                    "identity_protocol": "JIS",
                    "implementation": "Python (tibet-y2k38 package)",
                },
                "production": {
                    "deployment": "Software bridge between legacy and modern systems",
                    "monitoring": "Continuous overflow detection and anomaly alerting",
                    "audit": "TIBET token chain for every translation",
                },
                "retirement": {
                    "condition": "When legacy device is physically replaced",
                    "data_retention": "TIBET audit chain preserved for compliance",
                },
            },
            "tibet_mapping": {
                "ERIN": "Translation values (input/output timestamps, format)",
                "ERAAN": "Device dependencies (JIS identities of connected systems)",
                "EROMHEEN": "Operational context (firmware, network state, profile)",
                "ERACHTER": "Intent (why this translation, overflow mitigation)",
            },
        }

    def full_report(self) -> dict[str, Any]:
        """Generate complete ISO 5338 compliance report."""
        return {
            "iso5338_compliance_report": {
                "data_lineage": self.data_lineage_report(),
                "lifecycle": self.lifecycle_report(),
            },
            "report_metadata": {
                "framework": "ISO/IEC 5338:2023",
                "main_author": "Rob van der Veer (Software Improvement Group)",
                "tool": "tibet-y2k38",
                "tibet_zenodo": "DOI:10.5281/zenodo.18712451",
                "jis_zenodo": "DOI:10.5281/zenodo.18712569",
            },
        }
