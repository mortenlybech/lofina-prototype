# Lofina – prototype

Klikbar prototype af en ny forside, produktlister (PLP) og produktside (PDP) til lofina.com.

## Sider

| Side | Fil |
|---|---|
| Forside | `index.html` |
| Alle sko | `footwear.html` |
| Kategorier | `boots.html`, `tall-boots.html`, `stretch-boots.html`, `shoes.html`, `sneakers.html`, `ballerinas.html`, `sandals.html`, `slippers.html`, `high-heels.html` |
| Produktside | `pdp.html` |

Nederst til venstre kan man skifte mellem hvid og grå produktbaggrund.

## Kør lokalt

```bash
python3 serve.py 8411
```

Åbn derefter http://localhost:8411.

## Bemærk

- Produktdata og billeder er hentet fra lofina.com og bruges kun til prototypen. Billederne indlæses direkte fra lofina.com.
- Produktnavne er oversat til engelsk automatisk og er ikke gennemlæst.
- Alle produkter åbner den samme produktside.
- Fontene i `fonts/` (Morion og Avenir) er licenserede fonte fra lofina.com.
