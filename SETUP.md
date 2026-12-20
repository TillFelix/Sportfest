# Einrichtung: Live-Spielplan mit Firebase

Kostenlos (Spark-Tarif). Du brauchst ein Google-Konto. Dauer etwa 10 Minuten.

1. **Projekt anlegen:** console.firebase.google.com öffnen, "Projekt hinzufügen", Namen z. B. `sportfest`, Google Analytics ausschalten.
2. **Datenbank:** Im Projekt links "Build" > "Realtime Database" > "Datenbank erstellen", Standort Europa (Belgien), erst im gesperrten Modus starten.
   Dann den Reiter "Regeln" öffnen, den Inhalt durch den Inhalt der Datei `database.rules.json` ersetzen und "Veröffentlichen" klicken.
   Die Regeln erlauben allen das Lesen, aber nur angemeldeten Organisatoren das Schreiben.
3. **Anmeldung:** "Build" > "Authentication" > "Los geht's" > "E-Mail/Passwort" aktivieren. Unter "Users" einen Nutzer hinzufügen (deine E-Mail und ein Passwort). Damit meldest du dich in der Organisator-Ansicht an.
4. **Web-App:** Zahnrad neben "Projektübersicht" > "Projekteinstellungen" > "Allgemein" > unten "Web-App hinzufügen" (Symbol `</>`). Die angezeigten Werte (`apiKey`, `authDomain`, `databaseURL`, `projectId`, `appId`) in `firebase-config.js` eintragen.
   Der `apiKey` ist kein Geheimnis, der Schutz kommt von den Regeln aus Schritt 2.
5. **Veröffentlichen:** In GitHub unter Settings > Pages "Deploy from a branch", Branch `main`, Ordner `/ (root)`. Das Repo muss dafür öffentlich sein.
   Unter Authentication > Settings > "Autorisierte Domains" die Adresse `DEINNAME.github.io` hinzufügen.

**Aufrufen:** Anzeige: `https://DEINNAME.github.io/Sportfest/`
Organisator: `https://DEINNAME.github.io/Sportfest/#organisator`
