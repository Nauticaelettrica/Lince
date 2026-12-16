# Lince

Sito di Lince, pubblicato su Cloudflare Workers (Worker `lince`).

Ogni modifica caricata sul ramo `main` viene pubblicata da sola da Cloudflare.

- `public/index.html`: la pagina dell'applicazione.
- `src/worker.js`: il codice che gira su Cloudflare. Fa il calcolo dei giri di
  compensazione (`/api/compensa`) e mostra la presentazione riservata
  (`/presentazione`), con la filigrana dell'email di chi la apre.
- `wrangler.jsonc`: le impostazioni del Worker.

L'accesso è protetto da Cloudflare Access (email + PIN), configurato nella
dashboard di Cloudflare e non in questo repository.

Ultimo aggiornamento di prova: 16 dicembre 2026.
