# LXC demo naredbe

## Uloga LXC-a u projektu

LXC se u ovom projektu koristi kao primjer tehnologije za system containere.
Za razliku od Dockera i Podmana, koji su najčešće usmjereni na pokretanje jedne aplikacije ili mikroservisa po containeru, LXC je prikladniji za izolirana Linux okruženja koja se ponašaju slično laganim virtualnim mašinama.

## Napomena za Windows

LXC se ne pokreće direktno na Windowsu na isti način kao Docker Desktop.
Za pravi LXC demo preporučuje se Linux okruženje, virtualna mašina s Ubuntu Serverom ili WSL distribucija s odgovarajućom podrškom.

U ovom projektu LXC se koristi kao scenarijski i operativni prikaz, dok se glavni aplikacijski prototip pokreće kroz Docker i Podman.

## Instalacija LXC-a na Ubuntu sustavu

```bash
sudo apt update
sudo apt install -y lxc lxc-templates