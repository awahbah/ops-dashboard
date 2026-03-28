"""Cloud cost endpoints.

Returns aggregated spend data across GCP and AWS. In production these
would call the respective billing APIs via httpx; for now they return
realistic mock data so the dashboard works immediately.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/api/costs", tags=["cloud-costs"])


@router.get("/summary")
async def cost_summary() -> dict:
    """Monthly spend broken down by cloud service."""
    return {
        "period": "2026-03",
        "total_spend_usd": 142_380,
        "by_provider": {
            "gcp": 89_240,
            "aws": 53_140,
        },
        "by_service": [
            {"service": "GKE (GCP)", "spend_usd": 38_500, "change_pct": -2.1},
            {"service": "Cloud SQL (GCP)", "spend_usd": 22_100, "change_pct": 4.5},
            {"service": "BigQuery (GCP)", "spend_usd": 14_800, "change_pct": -8.3},
            {"service": "Cloud Run (GCP)", "spend_usd": 8_640, "change_pct": 12.0},
            {"service": "GCP Other", "spend_usd": 5_200, "change_pct": 1.0},
            {"service": "ECS/Fargate (AWS)", "spend_usd": 18_700, "change_pct": -1.4},
            {"service": "RDS (AWS)", "spend_usd": 15_200, "change_pct": 3.2},
            {"service": "S3 (AWS)", "spend_usd": 7_400, "change_pct": -0.5},
            {"service": "CloudFront (AWS)", "spend_usd": 6_300, "change_pct": 5.8},
            {"service": "AWS Other", "spend_usd": 5_540, "change_pct": 2.1},
        ],
    }


@router.get("/trends")
async def cost_trends() -> dict:
    """Six-month spend trend by provider."""
    return {
        "months": [
            {"month": "2025-10", "gcp": 84_100, "aws": 51_200, "total": 135_300},
            {"month": "2025-11", "gcp": 86_500, "aws": 50_800, "total": 137_300},
            {"month": "2025-12", "gcp": 91_200, "aws": 52_600, "total": 143_800},
            {"month": "2026-01", "gcp": 88_400, "aws": 53_900, "total": 142_300},
            {"month": "2026-02", "gcp": 87_900, "aws": 52_500, "total": 140_400},
            {"month": "2026-03", "gcp": 89_240, "aws": 53_140, "total": 142_380},
        ],
    }


@router.get("/recommendations")
async def cost_recommendations() -> dict:
    """Actionable cost optimization recommendations."""
    return {
        "total_estimated_savings_usd": 18_750,
        "recommendations": [
            {
                "id": "rec-001",
                "category": "rightsizing",
                "title": "Downsize 12 underutilized GKE nodes",
                "description": "Nodes in the staging cluster average <15% CPU. "
                "Switch from e2-standard-8 to e2-standard-4.",
                "estimated_savings_usd": 7_200,
                "effort": "low",
                "provider": "gcp",
            },
            {
                "id": "rec-002",
                "category": "commitment",
                "title": "Purchase 1-year CUD for Cloud SQL",
                "description": "Production Cloud SQL instances have been stable for "
                "6+ months. A 1-year committed use discount saves ~25%.",
                "estimated_savings_usd": 5_500,
                "effort": "low",
                "provider": "gcp",
            },
            {
                "id": "rec-003",
                "category": "cleanup",
                "title": "Delete 340 GB of orphaned EBS snapshots",
                "description": "Snapshots from terminated EC2 instances in us-east-1 "
                "are still incurring storage charges.",
                "estimated_savings_usd": 1_050,
                "effort": "low",
                "provider": "aws",
            },
            {
                "id": "rec-004",
                "category": "storage-tiering",
                "title": "Move cold S3 data to Glacier Instant Retrieval",
                "description": "28 TB in the analytics-archive bucket hasn't been "
                "accessed in 90+ days. Lifecycle rule would cut cost ~68%.",
                "estimated_savings_usd": 3_200,
                "effort": "medium",
                "provider": "aws",
            },
            {
                "id": "rec-005",
                "category": "networking",
                "title": "Replace NAT Gateway with VPC endpoints for S3/DynamoDB",
                "description": "Cross-AZ NAT traffic to S3 adds ~$1,800/mo. "
                "Gateway endpoints are free.",
                "estimated_savings_usd": 1_800,
                "effort": "medium",
                "provider": "aws",
            },
        ],
    }
