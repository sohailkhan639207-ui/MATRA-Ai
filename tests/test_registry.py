from matra.registry import DEPARTMENTS


def test_team_registry():
    assert len(DEPARTMENTS) == 12
    assert len([agent for department in DEPARTMENTS.values() for agent in department["agents"]]) >= 50
    assert "Meta Campaign Analyst" in DEPARTMENTS["meta_ads"]["agents"]
    assert "Sales Strategist" in DEPARTMENTS["sales"]["agents"]
