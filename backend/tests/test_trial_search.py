from app.schemas import ResearchQuery
from app.trial_search import map_study


def test_map_study_extracts_core_fields():
    study = {
        "protocolSection": {
            "identificationModule": {
                "nctId": "NCT00000001",
                "briefTitle": "Example oncology study",
            },
            "statusModule": {"overallStatus": "RECRUITING"},
            "designModule": {"phases": ["PHASE2"], "studyType": "INTERVENTIONAL"},
            "conditionsModule": {"conditions": ["Lung Cancer"]},
            "armsInterventionsModule": {
                "interventions": [{"name": "Pembrolizumab"}]
            },
            "eligibilityModule": {
                "minimumAge": "18 Years",
                "sex": "ALL",
            },
        }
    }
    result = map_study(study)
    assert result.nct_id == "NCT00000001"
    assert result.overall_status == "RECRUITING"
    assert result.interventions == ["Pembrolizumab"]
    assert result.url.endswith("/NCT00000001")


def test_query_schema_limits_result_count():
    query = ResearchQuery(condition="lung cancer", max_results=10)
    assert query.max_results == 10
