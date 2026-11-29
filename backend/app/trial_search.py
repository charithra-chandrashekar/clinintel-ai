import httpx
from .config import settings
from .schemas import ResearchQuery, TrialResult


def _as_list(value):
    return value if isinstance(value, list) else []


def map_study(study: dict) -> TrialResult:
    protocol = study.get("protocolSection", {})
    identification = protocol.get("identificationModule", {})
    status = protocol.get("statusModule", {})
    design = protocol.get("designModule", {})
    conditions_module = protocol.get("conditionsModule", {})
    interventions_module = protocol.get("armsInterventionsModule", {})
    description = protocol.get("descriptionModule", {})
    eligibility = protocol.get("eligibilityModule", {})

    nct_id = identification.get("nctId", "")
    interventions = [
        item.get("name", "")
        for item in _as_list(interventions_module.get("interventions"))
        if item.get("name")
    ]

    return TrialResult(
        nct_id=nct_id,
        brief_title=identification.get("briefTitle", "Title unavailable"),
        overall_status=status.get("overallStatus"),
        phases=_as_list(design.get("phases")),
        study_type=design.get("studyType"),
        conditions=_as_list(conditions_module.get("conditions")),
        interventions=interventions,
        brief_summary=description.get("briefSummary"),
        eligibility_criteria=eligibility.get("eligibilityCriteria"),
        minimum_age=eligibility.get("minimumAge"),
        maximum_age=eligibility.get("maximumAge"),
        sex=eligibility.get("sex"),
        url=f"https://clinicaltrials.gov/study/{nct_id}" if nct_id else "https://clinicaltrials.gov/",
    )


def search_trials(query: ResearchQuery) -> tuple[int, list[TrialResult]]:
    if not query.condition:
        return 0, []

    params = {
        "query.cond": query.condition,
        "pageSize": min(query.max_results, settings.max_results),
        "format": "json",
        "countTotal": "true",
    }
    if query.intervention:
        params["query.intr"] = query.intervention
    if query.recruiting_only:
        params["filter.overallStatus"] = "RECRUITING"

    headers = {"User-Agent": "ClinIntelAI/0.1 (local research prototype)"}
    try:
        response = httpx.get(
            settings.clinicaltrials_api,
            params=params,
            headers=headers,
            timeout=30.0,
        )
        response.raise_for_status()
    except httpx.TimeoutException as exc:
        raise RuntimeError("ClinicalTrials.gov did not respond before the timeout.") from exc
    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"ClinicalTrials.gov returned HTTP {exc.response.status_code}."
        ) from exc
    except httpx.RequestError as exc:
        raise RuntimeError("Could not connect to ClinicalTrials.gov. Check your internet connection.") from exc

    payload = response.json()
    studies = payload.get("studies", [])
    trials = [map_study(study) for study in studies]
    return int(payload.get("totalCount", len(trials))), trials
