from app.decision_engine import analyze_scenario


def test_docker_recommendation_for_compose_and_cicd():
    result = analyze_scenario("Trebam web API za razvoj, CI/CD i Docker Compose demo.")
    assert result["recommended_technology"] == "Docker"


def test_podman_recommendation_for_rootless_security():
    result = analyze_scenario("Trebam sigurno rootless pokretanje bez root privilegija na Linux serveru.")
    assert result["recommended_technology"] == "Podman"


def test_lxc_recommendation_for_linux_system_container():
    result = analyze_scenario("Trebam izolirano Ubuntu Linux okruženje s više procesa, SSH i systemd.")
    assert result["recommended_technology"] == "LXC"


def test_ai_context_mentions_docker_or_podman():
    result = analyze_scenario("Trebam AI inference API za klasifikaciju teksta.")
    assert result["recommended_technology"] in ["Docker", "Podman"]