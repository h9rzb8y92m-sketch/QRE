# QRE

App di studio per l'esame di Quality and Reliability in Electronics: 236 quiz a risposta multipla, simulazioni con penalità per gli errori, 36 domande aperte, schede di teoria con le pagine della dispensa, statistiche e un piano che si adatta ai giorni rimasti. In italiano e inglese. An ORENSO Production.

- `index.html`: porta all'app quando si apre il sito
- `dist/index.html`: l'app completa, si apre nel browser. Gli altri file di `dist/` servono per l'icona, il nome e l'uso senza internet
- `ios/QRE.xcodeproj`: progetto per iPhone e iPad (istruzioni in `ios/LEGGIMI.txt`)
- `src/`: codice, stile e icona
- `data/`: domande, traduzioni, teoria e domande aperte
- `build/`: suoni e pagine della dispensa già convertiti

## Punteggio

Domanda giusta 1, sbagliata −0,5, lasciata vuota 0. Se segni solo una parte delle risposte corrette, prendi quella parte. Voto = 30 × punti / domande.

## Modificare e ricostruire

Servono Python 3 e Node.js.

    npm install
    python3 build.py

Il comando aggiorna `dist/` e la copia usata da Xcode. Se cambia la dispensa, `python3 pages.py dispensa.pdf` riconverte le pagine (servono `pymupdf` e `pillow`).
