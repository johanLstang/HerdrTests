# HerdrTests V2 · E-17

Isolerad Python-pilot på en egen målbranch. Endast standardbiblioteket används.

## Använda status_report

Precis som `count_pending` tar `status_report` en lista med strängar. Funktionen
höjer `TypeError` om argumentet inte är en lista eller om något element inte är
en sträng. Den ändrar inte listan.

`status_report` returnerar en dict med antalet exakta träffar för `Pending`,
`InProgress` och `Done`. Okända strängar ignoreras. Alla tre nycklar finns
alltid med, och statusar som saknas får värdet noll.

```pycon
>>> from status_report import status_report
>>> status_report(["Done", "Pending", "Unknown", "Done", "pending"])
{'Pending': 1, 'InProgress': 0, 'Done': 2}
```

## Köra testerna

```sh
python3 -m unittest discover -s tests
```
