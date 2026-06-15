from typing import Dict


def analyze_scenario(description: str) -> Dict:
    text = description.lower()

    scores = {
        "Docker": {
            "score": 0,
            "reasons": []
        },
        "Podman": {
            "score": 0,
            "reasons": []
        },
        "LXC": {
            "score": 0,
            "reasons": []
        }
    }

    docker_keywords = [
        "ci/cd", "cicd", "compose", "development", "razvoj",
        "web", "api", "mikroservis", "microservice", "prototip",
        "brzo", "jednostavno", "student", "demo", "dockerfile"
    ]

    for keyword in docker_keywords:
        if keyword in text:
            scores["Docker"]["score"] += 2
            scores["Docker"]["reasons"].append(
                f"Scenarij sadrži '{keyword}', što odgovara Docker workflowu za razvoj, Compose i CI/CD."
            )

    podman_keywords = [
        "rootless", "sigurnost", "security", "bez root", "daemonless",
        "production", "linux server", "privilegije", "hardening",
        "enterprise", "oci", "non-root"
    ]

    for keyword in podman_keywords:
        if keyword in text:
            scores["Podman"]["score"] += 3
            scores["Podman"]["reasons"].append(
                f"Scenarij sadrži '{keyword}', što favorizira Podman zbog rootless i daemonless pristupa."
            )

    lxc_keywords = [
        "system container", "linux okruženje", "ubuntu", "više procesa",
        "ssh", "virtualna mašina", "vm", "lab", "izolirani sustav",
        "operativni sustav", "systemd", "server kao vm"
    ]

    for keyword in lxc_keywords:
        if keyword in text:
            scores["LXC"]["score"] += 3
            scores["LXC"]["reasons"].append(
                f"Scenarij sadrži '{keyword}', što odgovara LXC modelu system containera."
            )

    ai_keywords = [
        "ai", "umjetna inteligencija", "machine learning", "ml",
        "model", "inference", "klasifikacija", "nlp", "llm"
    ]

    for keyword in ai_keywords:
        if keyword in text:
            scores["Docker"]["score"] += 2
            scores["Podman"]["score"] += 2
            scores["Docker"]["reasons"].append(
                f"AI pojam '{keyword}' je prikladan za aplikacijski container i Docker ekosustav."
            )
            scores["Podman"]["reasons"].append(
                f"AI pojam '{keyword}' se može sigurno pokrenuti i kroz Podman rootless container."
            )

    if all(data["score"] == 0 for data in scores.values()):
        scores["Docker"]["score"] = 2
        scores["Docker"]["reasons"].append(
            "Nema dovoljno specifičnih sigurnosnih ili system-container zahtjeva, pa je Docker najbolji opći izbor."
        )

    recommended = max(scores.items(), key=lambda item: item[1]["score"])[0]

    explanation_map = {
        "Docker": (
            "Docker je preporučen jer je najprikladniji za razvoj, CI/CD, "
            "Docker Compose workflow i brzo pakiranje aplikacijskih servisa."
        ),
        "Podman": (
            "Podman je preporučen jer scenarij naglašava sigurnost, rootless pokretanje "
            "i izbjegavanje centralnog privilegiranog daemon procesa."
        ),
        "LXC": (
            "LXC je preporučen jer scenarij više odgovara izoliranom Linux okruženju "
            "ili system-container pristupu nego klasičnom aplikacijskom containeru."
        )
    }

    return {
        "recommended_technology": recommended,
        "explanation": explanation_map[recommended],
        "scores": [
            {
                "technology": tech,
                "score": data["score"],
                "reasons": data["reasons"] or [
                    "Nema posebno jakih indikatora za ovu tehnologiju u zadanom scenariju."
                ]
            }
            for tech, data in scores.items()
        ],
        "security_notes": [
            "Docker treba dodatno učvrstiti kroz non-root korisnika, minimalne imagee i ograničenje privilegija.",
            "Podman je prikladan za rootless pokretanje i smanjenje rizika povezanog s privilegiranim daemon procesom.",
            "LXC zahtijeva pažljivu konfiguraciju profila, mreže i privilegija jer se ponaša bliže izoliranom Linux sustavu."
        ],
        "operational_notes": [
            "Docker ima najširi ekosustav i dobru podršku za edukaciju, razvoj i CI/CD.",
            "Podman je vrlo dobar za Linux servere i sigurnosno osjetljiva okruženja.",
            "LXC je koristan za lab okruženja, testiranje distribucija i scenarije s više procesa."
        ],
        "ai_context_example": (
            "U AI scenariju, inference API može se zapakirati kao container. "
            "Docker je praktičan za razvoj i CI/CD, dok je Podman prikladan kada se isti servis želi pokretati rootless."
        )
    }