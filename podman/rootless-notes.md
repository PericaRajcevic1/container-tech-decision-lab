# Podman rootless pristup

## Uloga Podmana u projektu

Podman se u ovom projektu koristi kao sigurnosno orijentirana alternativa Dockeru.
Za razliku od klasičnog Docker pristupa, Podman nema centralni daemon proces koji upravlja containerima.

## Zašto je rootless pristup važan?

Kod rootless pristupa container se pokreće bez root privilegija korisnika na host sustavu.
Time se smanjuje rizik da kompromitirani container direktno ugrozi cijeli host.

## Sigurnosne prednosti

- nema centralnog privilegiranog daemon procesa
- container procesi se mogu pokretati kao običan korisnik
- manja površina napada
- dobra kompatibilnost s OCI container imageima
- sličan CLI kao Docker, što olakšava migraciju

## Operativne napomene

Podman je posebno prikladan za Linux servere, sigurnosno osjetljiva okruženja i scenarije u kojima administratori žele izbjeći stalno aktivan Docker daemon.

Na Windowsu se Podman obično koristi preko Podman Desktopa i Podman machine okruženja koje pokreće Linux VM/WSL backend.

## Usporedba s Dockerom

Docker je praktičniji za edukaciju, brzi razvoj i Docker Compose workflow.
Podman je prikladniji kada su prioritet sigurnost, rootless izvršavanje i daemonless arhitektura.

## Zaključak

Za AI inference API iz ovog projekta Docker je jednostavniji za demonstraciju, ali Podman je sigurnosno bolji izbor za rootless produkcijsko pokretanje na Linux serveru.