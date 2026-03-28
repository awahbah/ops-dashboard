"""Fleet / endpoint management endpoints.

Aggregates device data from Jamf Pro (macOS/iOS) and Microsoft Intune
(Windows). In production, these call the Jamf Pro API and Microsoft Graph
API respectively; mock data is returned for now.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/fleet", tags=["fleet-status"])


@router.get("/summary")
async def fleet_summary() -> dict:
    """Device counts by OS and overall compliance rate."""
    return {
        "total_devices": 1_247,
        "compliance_rate_pct": 94.3,
        "by_os": [
            {
                "os": "macOS",
                "count": 680,
                "managed_by": "Jamf Pro",
                "compliant": 648,
                "noncompliant": 32,
            },
            {
                "os": "Windows",
                "count": 412,
                "managed_by": "Intune",
                "compliant": 389,
                "noncompliant": 23,
            },
            {
                "os": "iOS",
                "count": 118,
                "managed_by": "Jamf Pro",
                "compliant": 112,
                "noncompliant": 6,
            },
            {
                "os": "Android",
                "count": 37,
                "managed_by": "Intune",
                "compliant": 27,
                "noncompliant": 10,
            },
        ],
        "enrollment_trend": {
            "last_30_days_enrolled": 34,
            "last_30_days_unenrolled": 12,
        },
    }


@router.get("/noncompliant")
async def noncompliant_devices() -> dict:
    """List of devices that are currently non-compliant with security baselines."""
    return {
        "total_noncompliant": 71,
        "devices": [
            {
                "device_name": "MBP-JSMITH-2024",
                "os": "macOS 14.2",
                "user": "jsmith@tillster.com",
                "managed_by": "Jamf Pro",
                "issues": [
                    "OS update overdue (14.7.4 available)",
                    "FileVault escrow key stale",
                ],
                "last_check_in": "2026-03-26T14:22:00Z",
            },
            {
                "device_name": "WIN-AJONES-DT01",
                "os": "Windows 11 23H2",
                "user": "ajones@tillster.com",
                "managed_by": "Intune",
                "issues": [
                    "BitLocker not enabled",
                    "Windows Defender definitions >7 days old",
                ],
                "last_check_in": "2026-03-25T09:15:00Z",
            },
            {
                "device_name": "MBP-KLEE-2023",
                "os": "macOS 13.6",
                "user": "klee@tillster.com",
                "managed_by": "Jamf Pro",
                "issues": ["OS two major versions behind (15.3.2 available)"],
                "last_check_in": "2026-03-24T18:40:00Z",
            },
            {
                "device_name": "IPAD-RECEPTION-03",
                "os": "iPadOS 16.7",
                "user": "shared-device",
                "managed_by": "Jamf Pro",
                "issues": ["Supervised mode not enabled", "VPP app update pending"],
                "last_check_in": "2026-03-26T08:00:00Z",
            },
            {
                "device_name": "WIN-MGARCIA-LT02",
                "os": "Windows 10 22H2",
                "user": "mgarcia@tillster.com",
                "managed_by": "Intune",
                "issues": [
                    "OS end-of-support (Windows 10)",
                    "Compliance policy check-in overdue",
                ],
                "last_check_in": "2026-03-20T11:30:00Z",
            },
        ],
    }
