# Container Technology Decision Lab

Projekt iz kolegija Kontejnerizacija i usluge u oblaku.

## Tema

Odabir tehnologije kontejnerizacije: Docker, Podman ili LXC.

## Cilj projekta

Cilj projekta je analizirati više praktičnih scenarija i za svaki odabrati najprikladniju tehnologiju kontejnerizacije.
Projekt uspoređuje Docker, Podman i LXC prema sigurnosnim, operativnim, arhitekturnim i troškovnim kriterijima.

## Praktični dio

Projekt sadrži FastAPI aplikaciju koja prima opis scenarija i vraća preporuku tehnologije:

- Docker
- Podman
- LXC

Aplikacija simulira AI-kontekst kroz odluku o tome koja je tehnologija najprikladnija za pokretanje AI inference API-ja, mikroservisa ili izoliranog Linux okruženja.

## Tehnologije

- Python 3.12
- FastAPI
- Docker
- Docker Compose
- Podman
- Kubernetes YAML
- LXC scenarijska analiza
- Pytest

## Lokalno pokretanje

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r app/requirements.txt
pytest
uvicorn app.main:app --reload