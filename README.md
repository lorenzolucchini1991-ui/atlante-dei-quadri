# Atlante dei quadri

Un'app per studiare i quadri più famosi della storia dell'arte, da Giotto a Mondrian e Picasso, e riconoscerli alle mostre.

- **Oggi**: scegli quanti minuti hai e l'app prepara la sessione del giorno (ripassi, opere nuove, un'interrogazione) e tiene il conto dei giorni di fila.
- **Studio libero**: prima conosci l'opera con il suo cartellino, poi la ritrovi senza nome (ripetizione dilazionata: 1, 3, 7, 16, 35 giorni).
- **Quiz**: domande veloci a scelta multipla.
- **Interrogazione**: 6 domande su un'opera (autore, titolo, anno, periodo, città, curiosità) e una pagella finale.
- **Galleria** e **Progressi**.

I progressi restano salvati nel browser (localStorage).

## Come è fatto

È un'unica pagina HTML senza dipendenze. `index.html` viene generato da `sorgente/`:

```bash
cd sorgente && python3 build.py
```

- `sorgente/data.py`: l'elenco delle opere (titolo, artista, anno, periodo, museo, curiosità).
- `sorgente/template.html`: la pagina, con stile e codice.
- `sorgente/build.py`: unisce i dati alla pagina e scrive `index.html`.

## Immagini

Le immagini in `img/` vengono da Wikipedia / Wikimedia Commons e sono opere in pubblico dominio. Le opere di Picasso sono ancora protette da diritto d'autore e non sono incluse: l'app rimanda a Wikipedia.
