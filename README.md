# 21Mentor – Blackjack Trainer

Ett träningsspel i webbläsaren för att lära sig blackjack enligt **grundstrategi** (basic strategy).

## Spela

Öppna `index.html` i valfri webbläsare, eller spela via GitHub Pages: https://21mentor.com/

## Installera som app

Öppna länken i mobilen. På iPhone trycker du på Dela och väljer **Lägg till på hemskärmen**. På Android väljer du **Installera app** i webbläsarens meny. Spelet fungerar sedan även utan internet.

## Så fungerar det

- Du spelar mot dealern och väljer *Ta kort*, *Stanna*, *Dubbla* eller *Dela*.
- Coachen visar vad grundstrategin rekommenderar och förklarar varför, eller ger återkoppling efter ditt beslut om du döljer råden.
- Panelen **Sannolikheter** visar, utifrån korten som är kvar i leken, risken att bli tjock om du tar ett kort, chansen att hamna på 17–21, chansen att dealern blir tjock och hur det går om du stannar nu. Siffrorna uppdateras för varje kort.
- **Korträkning (Hi-Lo):** spelet delar ut ur en kortsko med snittkort. Running count, true count och lekar kvar kan visas eller döljas.
- **Fokusträning:** träna bara på hårda händer, mjuka händer eller par.
- **Lekpengar:** du börjar med 1 000 marker och väljer insats (5, 10, 25 eller 100) före varje hand. Vinster och förluster följer insatsen, och blackjack betalar 3:2. Tar markerna slut fyller du på gratis. Markerna kan aldrig köpas eller växlas till riktiga pengar. Lekpengarna kan slås av under Inställningar.
- **Omdöme efter handen:** appen skiljer på beslut och resultat, till exempel "Rätt beslut – otur den här gången!", och visar vilka beslut som kunde ha varit bättre.
- **Varför?:** knappen hos coachen visar huvudskälet till rådet och jämför snittresultatet för alla tillåtna val, räknat på dina regler (och på true count när rådet är en avvikelse). Ingår i Pro. Gratis tre händer per dag (`WHY_FREE` i `index.html`).
- **Svit:** rätta beslut i rad räknas när råden är dolda. Ny rekordsvit (minst 5) och uppnått dagsmål firas med konfetti, men inte vinster.
- **Snabbt spel:** en inställning som stänger av kort- och markerrörelser, puls och konfetti. Telefonens inställning för minskad rörelse gör samma sak.
- **Historik:** se dina tidigare beslut och filtrera fram dina misstag. De senaste 50 händerna och räknarna överst sparas på enheten tills du trycker på Rensa.
- **Inställningar:** 4, 6 eller 8 lekar, om dealern stannar eller drar på mjuk 17, surrender och blandningssätt. Coachen anpassar strategin efter reglerna.
- Statistiken visar antal omgångar, träningspoäng och hur stor andel av dina beslut som var rätt.
- Språk: svenska, engelska, norska, danska, finska, tyska, spanska, katalanska, portugisiska, franska, italienska, nederländska, afrikaans, polska, turkiska, azerbajdzjanska, kazakiska, uzbekiska, georgiska, japanska, koreanska, kinesiska (förenklad och traditionell), hindi, nepali, bengali, urdu, ryska, ukrainska, indonesiska, vietnamesiska, thailändska, tjeckiska, slovakiska, kroatiska, bosniska, serbiska, slovenska, makedonska, bulgariska, litauiska, lettiska, estniska, albanska, isländska, malajiska, filippinska, swahili, grekiska, rumänska, ungerska, arabiska, persiska och hebreiska (arabiska, persiska, urdu och hebreiska visas höger till vänster). Spelet väljer webbläsarens språk automatiskt första gången. Översättningarna finns i objektet `T` i `index.html`.

## Regler

Standard är sex kortlekar i en kortsko som blandas om vid snittkortet (75 %), och att dealern stannar på mjuk 17. Reglerna går att ändra under Inställningar. Dubbling efter delning är tillåten, delade ess får ett kort. Ingen försäkring eller surrender. Blackjack betalar 3:2.

Endast virtuella poäng, inga riktiga pengar. Blackjack har normalt negativt förväntat värde för spelaren.
