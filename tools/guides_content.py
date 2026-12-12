# Innehåll för strategisidorna. Ett block per språk.
# Blocktyper: ('h2',text) ('p',html) ('ul',[html,...]) ('ol',[...]) ('chart',) ('dev',) ('cta',)
C={}
C['en']=dict(
 name='English',ui=dict(guides='Guides',cta='Practice in 21Mentor',ctasub='Free, right in your browser. Counting School, drills and a coach that checks every decision.',open='Open the trainer',hand='Your hand',up='Dealer upcard',hard='Hard totals',soft='Soft totals',pairs='Pairs',H='Hit',S='Stand',D='Double, otherwise hit',Ds='Double, otherwise stand',P='Split',rules='Rules: 6 decks, dealer stands on soft 17, double after split allowed, no surrender.',act='Play',at='True count',other='More guides',disc='21Mentor is a training app with virtual points only. It is not a casino and never uses real money.',ins='Insurance',sur='Surrender',otherwise='otherwise',home='Home'),
 pages={
 'how-to-count-cards':dict(t='How to Count Cards in Blackjack: Hi-Lo Step by Step',d='Learn card counting from scratch with the Hi-Lo system: card values, running count, true count and betting. Free trainer included.',h='How to count cards in blackjack',b=[
  ('p','Card counting is not magic and you do not need a photographic memory. You keep one number in your head and adjust it as cards are dealt. When the number is high, the remaining cards favor you. The most popular system is <b>Hi-Lo</b>, and this guide takes you through it step by step.'),
  ('h2','1. Give every card a value'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (low cards)','<b>7, 8, 9</b> = 0 (neutral)','<b>10, J, Q, K, A</b> = −1 (high cards)']),
  ('p','Low cards help the dealer, high cards help you: they make blackjacks (paid 3:2) and doubles stronger, and they make the dealer bust more often. When low cards leave the shoe, the shoe gets richer in high cards.'),
  ('h2','2. Keep a running count'),('p','Start at 0 when the shoe is shuffled. Add the value of every card you see: your cards, the dealer’s and the other players’. That total is the <b>running count</b>. A whole deck adds up to exactly 0, which makes a good self-test.'),
  ('p','Tip: count in pairs. A high card and a low card cancel out, so you only need to count what is left over.'),
  ('h2','3. Convert to a true count'),('p','A running count of +6 means a lot with one deck left and little with six decks left. Divide the running count by the number of decks remaining and drop the decimals. That is the <b>true count</b>. Example: running count +9 with 3 decks left gives a true count of +3.'),
  ('p','You estimate the decks left by looking at the discard tray. With 2 of 6 decks in the tray, about 4 decks remain.'),
  ('h2','4. Bet by the true count'),('p','At a true count of +1 or lower, bet the minimum. As the count rises, raise your bet. A common ramp: +2 = 2 units, +3 = 4 units, +4 = 6 units, +5 or more = 8 units. This is where the edge comes from.'),
  ('h2','5. Change your play at certain counts'),('p','Some decisions change with the count, for example standing on 16 against a 10 at a true count of 0 or higher, and taking insurance at +3 or higher. These are called <a href="illustrious-18.html">deviations</a>. Learn <a href="basic-strategy.html">basic strategy</a> first.'),
  ('h2','How to practice'),('ol',['Name the value of single cards until it is automatic.','Count down a full deck in under 60 seconds (experts do it in about 25).','Count at a real table pace with several players.','Add the true count, betting and deviations.']),
  ('cta',),
  ('h2','Is card counting legal?'),('p','Counting cards in your head is generally legal, since you only use information everyone at the table can see. Casinos are private businesses, however, and may ask a player to stop playing blackjack. Rules vary by country, so check what applies where you play.')]),
 'basic-strategy':dict(t='Blackjack Basic Strategy Chart (6 Decks) with Explanations',d='The complete blackjack basic strategy chart for 6 decks: hard totals, soft totals and pairs, with simple explanations and a free trainer.',h='Blackjack basic strategy',b=[
  ('p','Basic strategy is the mathematically best decision for every combination of your hand and the dealer’s upcard. It is worked out by computer simulation, and it lowers the house edge to around half a percent. You need it before card counting is worth anything.'),
  ('chart',),
  ('h2','How to read the chart'),('ul',['Find your hand on the left and the dealer’s upcard at the top.','<b>Hard</b> hands have no ace, or an ace that must count as 1.','<b>Soft</b> hands have an ace that counts as 11, for example A+6 = soft 17.','Check <b>pairs</b> first, then soft, then hard.']),
  ('h2','The rules that matter most'),('ul',['Always split aces and eights. Never split tens or fives.','Stand on hard 12–16 against a dealer 2–6 (12 hits against 2 and 3), because the dealer busts often.','Hit hard 12–16 against 7–A, because the dealer will often make 17 or more.','Double 11 against everything but an ace, and 10 against 2–9.','Never take insurance unless you count cards.']),
  ('cta',),('p','When you know the chart, the next step is <a href="how-to-count-cards.html">card counting</a> and <a href="illustrious-18.html">deviations</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 and Fab 4: Blackjack Deviations by True Count',d='The most valuable blackjack strategy deviations for card counters: the Illustrious 18 and the Fab 4 surrenders, with true count indexes.',h='Illustrious 18 and Fab 4',b=[
  ('p','Card counters do not only change their bets. At certain true counts the best play changes too. The <b>Illustrious 18</b> are the eighteen deviations that are worth the most, and the <b>Fab 4</b> are four extra surrender plays. Together they give most of the value you can get from changing your play.'),
  ('dev',),
  ('h2','How to use the table'),('p','Find your hand and the dealer’s upcard. If the true count is equal to or higher than the index, make the first play. Otherwise make the second. The indexes are for Hi-Lo with 6 decks where the dealer stands on soft 17.'),
  ('h2','The most important ones'),('ul',['<b>Insurance at +3:</b> the single most valuable deviation.','<b>16 against 10:</b> stand at 0 or higher.','<b>15 against 10:</b> stand at +4 or higher.','<b>10 against 10 and 11 against A:</b> double when the count is high.']),
  ('cta',),('p','New to counting? Start with <a href="how-to-count-cards.html">how to count cards</a>.')]),
 })

C['sv']=dict(
 name='Svenska',ui=dict(guides='Guider',cta='Träna i 21Mentor',ctasub='Gratis, direkt i webbläsaren. Räkneskolan, övningar och en coach som kollar varje beslut.',open='Öppna tränaren',hand='Din hand',up='Dealerns kort',hard='Hårda händer',soft='Mjuka händer',pairs='Par',H='Ta kort',S='Stanna',D='Dubbla, annars ta kort',Ds='Dubbla, annars stanna',P='Dela',rules='Regler: 6 kortlekar, dealern stannar på mjuk 17, dubbling efter delning tillåten, ingen surrender.',act='Spel',at='True count',other='Fler guider',disc='21Mentor är en träningsapp med låtsaspoäng. Det är inget kasino och använder aldrig riktiga pengar.',ins='Försäkring',sur='Ge upp',otherwise='annars',home='Start'),
 pages={
 'how-to-count-cards':dict(t='Så räknar du kort i blackjack: Hi-Lo steg för steg',d='Lär dig korträkning från grunden med Hi-Lo: kortens värden, running count, true count och insatser. Gratis tränare ingår.',h='Så räknar du kort i blackjack',b=[
  ('p','Korträkning är ingen magi och du behöver inget fotografiskt minne. Du håller ett enda tal i huvudet och justerar det när korten delas ut. När talet är högt gynnar de kvarvarande korten dig. Det populäraste systemet heter <b>Hi-Lo</b>, och här går vi igenom det steg för steg.'),
  ('h2','1. Ge varje kort ett värde'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (låga kort)','<b>7, 8, 9</b> = 0 (neutrala)','<b>10, kn, D, K, E</b> = −1 (höga kort)']),
  ('p','Låga kort hjälper dealern och höga kort hjälper dig: de ger fler blackjack (betalas 3:2), starkare dubblingar och får dealern att spricka oftare. När låga kort lämnar skon blir den rikare på höga kort.'),
  ('h2','2. Håll en running count'),('p','Börja på 0 när skon blandas. Lägg till värdet av varje kort du ser: dina, dealerns och de andra spelarnas. Summan är din <b>running count</b>. En hel kortlek blir exakt 0, vilket är ett bra självtest.'),
  ('p','Tips: räkna i par. Ett högt och ett lågt kort tar ut varandra, så du behöver bara räkna det som blir över.'),
  ('h2','3. Räkna om till true count'),('p','En running count på +6 betyder mycket med en kortlek kvar och lite med sex kvar. Dela running count med antalet kortlekar som återstår och stryk decimalerna. Det är din <b>true count</b>. Exempel: running count +9 med 3 lekar kvar ger true count +3.'),
  ('p','Antalet lekar som återstår uppskattar du genom att titta i slänghögen. Ligger 2 av 6 lekar där återstår ungefär 4.'),
  ('h2','4. Satsa efter true count'),('p','Vid true count +1 eller lägre satsar du minsta insats. När räkningen stiger höjer du. En vanlig stege: +2 = 2 enheter, +3 = 4, +4 = 6, +5 eller mer = 8 enheter. Det är här fördelen uppstår.'),
  ('h2','5. Ändra spelet vid vissa räkningar'),('p','Vissa beslut ändras med räkningen, till exempel att stanna på 16 mot 10 vid true count 0 eller högre och att ta försäkring vid +3 eller högre. De kallas <a href="illustrious-18.html">avvikelser</a>. Lär dig <a href="basic-strategy.html">grundstrategin</a> först.'),
  ('h2','Så tränar du'),('ol',['Säg värdet på enstaka kort tills det sitter i ryggmärgen.','Räkna igenom en hel kortlek på under 60 sekunder (proffs klarar det på cirka 25).','Räkna i riktigt bordstempo med flera spelare.','Lägg till true count, insatser och avvikelser.']),
  ('cta',),
  ('h2','Är korträkning lagligt?'),('p','Att räkna kort i huvudet är i regel lagligt, eftersom du bara använder information som alla vid bordet ser. Kasinon är dock privata företag och kan be en spelare att sluta spela blackjack. Reglerna skiljer sig mellan länder, så kontrollera vad som gäller där du spelar.')]),
 'basic-strategy':dict(t='Grundstrategi i blackjack: tabell för 6 lekar med förklaringar',d='Komplett grundstrategitabell för blackjack med 6 lekar: hårda händer, mjuka händer och par, med enkla förklaringar och gratis tränare.',h='Grundstrategi i blackjack',b=[
  ('p','Grundstrategin är det matematiskt bästa beslutet för varje kombination av din hand och dealerns synliga kort. Den är framräknad med datorsimuleringar och sänker husets fördel till ungefär en halv procent. Du behöver den innan korträkning är värd något.'),
  ('chart',),
  ('h2','Så läser du tabellen'),('ul',['Hitta din hand till vänster och dealerns kort överst.','<b>Hårda</b> händer har inget ess, eller ett ess som måste räknas som 1.','<b>Mjuka</b> händer har ett ess som räknas som 11, till exempel E+6 = mjuk 17.','Kolla <b>par</b> först, sedan mjuka och sist hårda.']),
  ('h2','De viktigaste reglerna'),('ul',['Dela alltid ess och åttor. Dela aldrig tior eller femmor.','Stanna på hård 12–16 mot dealerns 2–6 (12 tar kort mot 2 och 3), eftersom dealern ofta spricker.','Ta kort på hård 12–16 mot 7–E, eftersom dealern ofta når 17 eller mer.','Dubbla 11 mot allt utom ess och 10 mot 2–9.','Ta aldrig försäkring om du inte räknar kort.']),
  ('cta',),('p','När du kan tabellen är nästa steg <a href="how-to-count-cards.html">korträkning</a> och <a href="illustrious-18.html">avvikelser</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 och Fab 4: avvikelser i blackjack efter true count',d='De mest värdefulla strategiavvikelserna för korträknare: Illustrious 18 och Fab 4 med index för true count.',h='Illustrious 18 och Fab 4',b=[
  ('p','Korträknare ändrar inte bara insatsen. Vid vissa true count ändras också det bästa spelet. <b>Illustrious 18</b> är de arton avvikelser som är värda mest, och <b>Fab 4</b> är fyra extra lägen för att ge upp. Tillsammans ger de det mesta av värdet du kan få genom att ändra spelet.'),
  ('dev',),
  ('h2','Så använder du tabellen'),('p','Hitta din hand och dealerns kort. Är true count lika med eller högre än indexet gör du det första spelet, annars det andra. Indexen gäller Hi-Lo med 6 lekar där dealern stannar på mjuk 17.'),
  ('h2','De viktigaste'),('ul',['<b>Försäkring vid +3:</b> den enskilt mest värdefulla avvikelsen.','<b>16 mot 10:</b> stanna vid 0 eller högre.','<b>15 mot 10:</b> stanna vid +4 eller högre.','<b>10 mot 10 och 11 mot E:</b> dubbla när räkningen är hög.']),
  ('cta',),('p','Ny på korträkning? Börja med <a href="how-to-count-cards.html">så räknar du kort</a>.')]),
 })

C['de']=dict(
 name='Deutsch',ui=dict(guides='Ratgeber',cta='Üben mit 21Mentor',ctasub='Kostenlos im Browser. Zählschule, Übungen und ein Coach, der jede Entscheidung prüft.',open='Trainer öffnen',hand='Deine Hand',up='Karte des Dealers',hard='Harte Hände',soft='Weiche Hände',pairs='Paare',H='Karte ziehen',S='Stehen',D='Verdoppeln, sonst Karte ziehen',Ds='Verdoppeln, sonst stehen',P='Teilen',rules='Regeln: 6 Decks, Dealer steht auf weicher 17, Verdoppeln nach Teilen erlaubt, kein Aufgeben.',act='Spielzug',at='True Count',other='Weitere Ratgeber',disc='21Mentor ist eine Trainings-App mit virtuellen Punkten. Es ist kein Casino und nutzt nie echtes Geld.',ins='Versicherung',sur='Aufgeben',otherwise='sonst',home='Start'),
 pages={
 'how-to-count-cards':dict(t='Karten zählen beim Blackjack: Hi-Lo Schritt für Schritt',d='Lerne Kartenzählen von Grund auf mit dem Hi-Lo-System: Kartenwerte, Running Count, True Count und Einsätze. Mit kostenlosem Trainer.',h='Karten zählen beim Blackjack',b=[
  ('p','Kartenzählen ist keine Magie, und du brauchst kein fotografisches Gedächtnis. Du behältst eine einzige Zahl im Kopf und passt sie an, während die Karten ausgeteilt werden. Ist die Zahl hoch, sind die restlichen Karten zu deinen Gunsten. Das beliebteste System heißt <b>Hi-Lo</b>, und dieser Ratgeber führt dich Schritt für Schritt hindurch.'),
  ('h2','1. Jede Karte bekommt einen Wert'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (niedrige Karten)','<b>7, 8, 9</b> = 0 (neutral)','<b>10, Bildkarten, Ass</b> = −1 (hohe Karten)']),
  ('p','Niedrige Karten helfen dem Dealer, hohe Karten helfen dir: Sie bringen mehr Blackjacks (3:2 ausgezahlt), stärkere Verdopplungen und lassen den Dealer öfter überkaufen. Verlassen niedrige Karten den Schlitten, wird er reicher an hohen Karten.'),
  ('h2','2. Den Running Count führen'),('p','Beginne bei 0, wenn der Schlitten gemischt wird. Addiere den Wert jeder Karte, die du siehst: deine, die des Dealers und die der anderen Spieler. Diese Summe ist der <b>Running Count</b>. Ein ganzes Deck ergibt genau 0, ein guter Selbsttest.'),
  ('p','Tipp: Zähle in Paaren. Eine hohe und eine niedrige Karte heben sich auf, du zählst nur den Rest.'),
  ('h2','3. In den True Count umrechnen'),('p','Ein Running Count von +6 bedeutet viel bei einem restlichen Deck und wenig bei sechs. Teile den Running Count durch die Zahl der verbleibenden Decks und lass die Nachkommastellen weg. Das ist der <b>True Count</b>. Beispiel: Running Count +9 bei 3 restlichen Decks ergibt True Count +3.'),
  ('p','Die restlichen Decks schätzt du mit einem Blick auf den Ablagestapel. Liegen dort 2 von 6 Decks, bleiben etwa 4.'),
  ('h2','4. Nach dem True Count setzen'),('p','Bei True Count +1 oder weniger setzt du den Mindesteinsatz. Steigt der Count, erhöhst du. Eine übliche Staffel: +2 = 2 Einheiten, +3 = 4, +4 = 6, +5 oder mehr = 8 Einheiten. Hier entsteht der Vorteil.'),
  ('h2','5. Bei bestimmten Counts anders spielen'),('p','Manche Entscheidungen ändern sich mit dem Count, etwa auf 16 gegen 10 stehen bei True Count 0 oder höher und die Versicherung nehmen ab +3. Das sind <a href="illustrious-18.html">Abweichungen</a>. Lerne zuerst die <a href="basic-strategy.html">Grundstrategie</a>.'),
  ('h2','So übst du'),('ol',['Nenne den Wert einzelner Karten, bis es automatisch geht.','Zähle ein ganzes Deck in unter 60 Sekunden durch (Profis schaffen es in etwa 25).','Zähle im echten Tischtempo mit mehreren Spielern.','Nimm True Count, Einsätze und Abweichungen dazu.']),
  ('cta',),
  ('h2','Ist Kartenzählen legal?'),('p','Kartenzählen im Kopf ist in der Regel legal, denn du nutzt nur Informationen, die alle am Tisch sehen. Casinos sind aber private Unternehmen und können einen Spieler bitten, kein Blackjack mehr zu spielen. Die Regeln unterscheiden sich je nach Land, prüfe also, was bei dir gilt.')]),
 'basic-strategy':dict(t='Blackjack Grundstrategie: Tabelle für 6 Decks mit Erklärungen',d='Die komplette Blackjack-Grundstrategie für 6 Decks: harte Hände, weiche Hände und Paare, einfach erklärt, mit kostenlosem Trainer.',h='Blackjack Grundstrategie',b=[
  ('p','Die Grundstrategie ist die mathematisch beste Entscheidung für jede Kombination aus deiner Hand und der offenen Karte des Dealers. Sie wurde per Computersimulation ermittelt und senkt den Hausvorteil auf etwa ein halbes Prozent. Ohne sie lohnt sich Kartenzählen nicht.'),
  ('chart',),
  ('h2','So liest du die Tabelle'),('ul',['Suche deine Hand links und die Karte des Dealers oben.','<b>Harte</b> Hände haben kein Ass oder ein Ass, das als 1 zählen muss.','<b>Weiche</b> Hände haben ein Ass, das als 11 zählt, zum Beispiel A+6 = weiche 17.','Prüfe zuerst <b>Paare</b>, dann weiche, dann harte Hände.']),
  ('h2','Die wichtigsten Regeln'),('ul',['Asse und Achten immer teilen. Zehnen und Fünfen nie teilen.','Auf harter 12–16 gegen 2–6 des Dealers stehen (12 zieht gegen 2 und 3), weil der Dealer oft überkauft.','Auf harter 12–16 gegen 7–A eine Karte ziehen, weil der Dealer oft 17 oder mehr erreicht.','11 gegen alles außer Ass verdoppeln, 10 gegen 2–9.','Nie die Versicherung nehmen, außer du zählst Karten.']),
  ('cta',),('p','Wenn du die Tabelle kannst, folgen <a href="how-to-count-cards.html">Kartenzählen</a> und <a href="illustrious-18.html">Abweichungen</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 und Fab 4: Blackjack-Abweichungen nach True Count',d='Die wertvollsten Strategieabweichungen für Kartenzähler: Illustrious 18 und Fab 4 mit True-Count-Indizes.',h='Illustrious 18 und Fab 4',b=[
  ('p','Kartenzähler ändern nicht nur ihren Einsatz. Bei bestimmten True Counts ändert sich auch der beste Spielzug. Die <b>Illustrious 18</b> sind die achtzehn wertvollsten Abweichungen, die <b>Fab 4</b> vier zusätzliche Situationen zum Aufgeben. Zusammen bringen sie den Großteil dessen, was Abweichungen wert sind.'),
  ('dev',),
  ('h2','So nutzt du die Tabelle'),('p','Suche deine Hand und die Karte des Dealers. Ist der True Count gleich oder höher als der Index, mach den ersten Spielzug, sonst den zweiten. Die Indizes gelten für Hi-Lo mit 6 Decks, Dealer steht auf weicher 17.'),
  ('h2','Die wichtigsten'),('ul',['<b>Versicherung ab +3:</b> die wertvollste einzelne Abweichung.','<b>16 gegen 10:</b> ab 0 stehen.','<b>15 gegen 10:</b> ab +4 stehen.','<b>10 gegen 10 und 11 gegen A:</b> bei hohem Count verdoppeln.']),
  ('cta',),('p','Neu beim Zählen? Starte mit <a href="how-to-count-cards.html">Karten zählen</a>.')]),
 })

C['es']=dict(
 name='Español',ui=dict(guides='Guías',cta='Practica en 21Mentor',ctasub='Gratis en tu navegador. Escuela de Conteo, ejercicios y un coach que revisa cada decisión.',open='Abrir el entrenador',hand='Tu mano',up='Carta del crupier',hard='Manos duras',soft='Manos blandas',pairs='Pares',H='Pedir',S='Plantarse',D='Doblar, si no pedir',Ds='Doblar, si no plantarse',P='Separar',rules='Reglas: 6 barajas, el crupier se planta con 17 blando, doblar tras separar permitido, sin rendición.',act='Jugada',at='True count',other='Más guías',disc='21Mentor es una app de entrenamiento con puntos virtuales. No es un casino y nunca usa dinero real.',ins='Seguro',sur='Rendirse',otherwise='si no',home='Inicio'),
 pages={
 'how-to-count-cards':dict(t='Cómo contar cartas en blackjack: Hi-Lo paso a paso',d='Aprende a contar cartas desde cero con el sistema Hi-Lo: valores, running count, true count y apuestas. Entrenador gratis incluido.',h='Cómo contar cartas en blackjack',b=[
  ('p','Contar cartas no es magia y no necesitas memoria fotográfica. Llevas un solo número en la cabeza y lo ajustas a medida que salen las cartas. Cuando el número es alto, las cartas que quedan te favorecen. El sistema más popular es <b>Hi-Lo</b>, y esta guía lo explica paso a paso.'),
  ('h2','1. Dale un valor a cada carta'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (cartas bajas)','<b>7, 8, 9</b> = 0 (neutras)','<b>10, J, Q, K, A</b> = −1 (cartas altas)']),
  ('p','Las cartas bajas ayudan al crupier y las altas te ayudan a ti: dan más blackjacks (pagados 3:2), dobles más fuertes y hacen que el crupier se pase más a menudo. Cuando salen cartas bajas del zapato, quedan más cartas altas.'),
  ('h2','2. Lleva el running count'),('p','Empieza en 0 cuando se baraja el zapato. Suma el valor de cada carta que veas: las tuyas, las del crupier y las de los demás jugadores. Ese total es el <b>running count</b>. Una baraja completa suma exactamente 0, una buena prueba.'),
  ('p','Consejo: cuenta por parejas. Una carta alta y una baja se anulan, así que solo cuentas lo que sobra.'),
  ('h2','3. Pásalo a true count'),('p','Un running count de +6 vale mucho con una baraja restante y poco con seis. Divide el running count entre las barajas que quedan y quita los decimales. Ese es el <b>true count</b>. Ejemplo: running count +9 con 3 barajas restantes da true count +3.'),
  ('p','Las barajas restantes se estiman mirando la bandeja de descartes. Si hay 2 de 6 barajas, quedan unas 4.'),
  ('h2','4. Apuesta según el true count'),('p','Con true count +1 o menos, apuesta el mínimo. Cuando sube, sube la apuesta. Una escala común: +2 = 2 unidades, +3 = 4, +4 = 6, +5 o más = 8 unidades. De aquí sale la ventaja.'),
  ('h2','5. Cambia la jugada con ciertos conteos'),('p','Algunas decisiones cambian con el conteo, por ejemplo plantarse con 16 contra 10 con true count 0 o más, y tomar el seguro con +3 o más. Se llaman <a href="illustrious-18.html">desviaciones</a>. Primero aprende la <a href="basic-strategy.html">estrategia básica</a>.'),
  ('h2','Cómo practicar'),('ol',['Di el valor de cartas sueltas hasta que sea automático.','Cuenta una baraja completa en menos de 60 segundos (los expertos tardan unos 25).','Cuenta al ritmo real de una mesa con varios jugadores.','Añade el true count, las apuestas y las desviaciones.']),
  ('cta',),
  ('h2','¿Es legal contar cartas?'),('p','Contar cartas mentalmente suele ser legal, porque solo usas información que ve toda la mesa. Pero los casinos son empresas privadas y pueden pedir a un jugador que deje de jugar al blackjack. Las normas varían según el país, así que comprueba las de tu lugar.')]),
 'basic-strategy':dict(t='Estrategia básica de blackjack: tabla para 6 barajas explicada',d='La tabla completa de estrategia básica de blackjack para 6 barajas: manos duras, blandas y pares, con explicaciones sencillas y entrenador gratis.',h='Estrategia básica de blackjack',b=[
  ('p','La estrategia básica es la decisión matemáticamente óptima para cada combinación de tu mano y la carta visible del crupier. Se calcula con simulaciones por ordenador y reduce la ventaja de la casa a cerca de medio por ciento. La necesitas antes de que contar cartas valga la pena.'),
  ('chart',),
  ('h2','Cómo leer la tabla'),('ul',['Busca tu mano a la izquierda y la carta del crupier arriba.','Las manos <b>duras</b> no tienen as, o tienen un as que debe valer 1.','Las manos <b>blandas</b> tienen un as que vale 11, por ejemplo A+6 = 17 blando.','Mira primero los <b>pares</b>, luego las blandas y después las duras.']),
  ('h2','Las reglas más importantes'),('ul',['Separa siempre ases y ochos. Nunca separes dieces ni cincos.','Plántate con 12–16 duro contra 2–6 del crupier (con 12 pide contra 2 y 3), porque el crupier se pasa a menudo.','Pide con 12–16 duro contra 7–A, porque el crupier suele llegar a 17 o más.','Dobla 11 contra todo menos el as, y 10 contra 2–9.','Nunca tomes el seguro si no cuentas cartas.']),
  ('cta',),('p','Cuando domines la tabla, sigue con <a href="how-to-count-cards.html">contar cartas</a> y las <a href="illustrious-18.html">desviaciones</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 y Fab 4: desviaciones de blackjack según el true count',d='Las desviaciones de estrategia más valiosas para contadores: Illustrious 18 y Fab 4, con índices de true count.',h='Illustrious 18 y Fab 4',b=[
  ('p','Los contadores no solo cambian la apuesta. Con ciertos true counts también cambia la mejor jugada. Las <b>Illustrious 18</b> son las dieciocho desviaciones que más valen, y las <b>Fab 4</b> son cuatro rendiciones adicionales. Juntas aportan la mayor parte del valor de cambiar la jugada.'),
  ('dev',),
  ('h2','Cómo usar la tabla'),('p','Busca tu mano y la carta del crupier. Si el true count es igual o mayor que el índice, haz la primera jugada; si no, la segunda. Los índices son para Hi-Lo con 6 barajas y crupier que se planta con 17 blando.'),
  ('h2','Las más importantes'),('ul',['<b>Seguro con +3:</b> la desviación individual más valiosa.','<b>16 contra 10:</b> plántate con 0 o más.','<b>15 contra 10:</b> plántate con +4 o más.','<b>10 contra 10 y 11 contra A:</b> dobla con conteo alto.']),
  ('cta',),('p','¿Nuevo en el conteo? Empieza por <a href="how-to-count-cards.html">cómo contar cartas</a>.')]),
 })

C['pt']=dict(
 name='Português',ui=dict(guides='Guias',cta='Pratique no 21Mentor',ctasub='Grátis, direto no navegador. Escola de Contagem, exercícios e um coach que confere cada decisão.',open='Abrir o treinador',hand='Sua mão',up='Carta do dealer',hard='Mãos duras',soft='Mãos macias',pairs='Pares',H='Pedir',S='Parar',D='Dobrar, senão pedir',Ds='Dobrar, senão parar',P='Separar',rules='Regras: 6 baralhos, o dealer para no 17 macio, dobrar após separar permitido, sem desistência.',act='Jogada',at='True count',other='Mais guias',disc='O 21Mentor é um app de treino com pontos virtuais. Não é um cassino e nunca usa dinheiro real.',ins='Seguro',sur='Desistir',otherwise='senão',home='Início'),
 pages={
 'how-to-count-cards':dict(t='Como contar cartas no blackjack: Hi-Lo passo a passo',d='Aprenda a contar cartas do zero com o sistema Hi-Lo: valores, running count, true count e apostas. Treinador grátis incluído.',h='Como contar cartas no blackjack',b=[
  ('p','Contar cartas não é mágica e você não precisa de memória fotográfica. Você guarda um único número na cabeça e o ajusta conforme as cartas saem. Quando o número está alto, as cartas restantes favorecem você. O sistema mais popular é o <b>Hi-Lo</b>, e este guia mostra passo a passo.'),
  ('h2','1. Dê um valor a cada carta'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (cartas baixas)','<b>7, 8, 9</b> = 0 (neutras)','<b>10, J, Q, K, A</b> = −1 (cartas altas)']),
  ('p','Cartas baixas ajudam o dealer e cartas altas ajudam você: geram mais blackjacks (pagos 3:2), dobras mais fortes e fazem o dealer estourar com mais frequência. Quando cartas baixas saem do shoe, sobram mais cartas altas.'),
  ('h2','2. Mantenha o running count'),('p','Comece em 0 quando o shoe é embaralhado. Some o valor de cada carta que você vê: as suas, as do dealer e as dos outros jogadores. Esse total é o <b>running count</b>. Um baralho inteiro soma exatamente 0, um ótimo teste.'),
  ('p','Dica: conte em pares. Uma carta alta e uma baixa se anulam, então você só conta o que sobra.'),
  ('h2','3. Converta para true count'),('p','Um running count de +6 vale muito com um baralho restante e pouco com seis. Divida o running count pelo número de baralhos restantes e descarte as casas decimais. Esse é o <b>true count</b>. Exemplo: running count +9 com 3 baralhos restantes dá true count +3.'),
  ('p','Você estima os baralhos restantes olhando a bandeja de descarte. Com 2 de 6 baralhos lá, restam cerca de 4.'),
  ('h2','4. Aposte pelo true count'),('p','Com true count +1 ou menos, aposte o mínimo. Quando sobe, aumente a aposta. Uma escala comum: +2 = 2 unidades, +3 = 4, +4 = 6, +5 ou mais = 8 unidades. É daí que vem a vantagem.'),
  ('h2','5. Mude a jogada em certas contagens'),('p','Algumas decisões mudam com a contagem, como parar com 16 contra 10 com true count 0 ou mais, e fazer seguro com +3 ou mais. São os <a href="illustrious-18.html">desvios</a>. Aprenda primeiro a <a href="basic-strategy.html">estratégia básica</a>.'),
  ('h2','Como treinar'),('ol',['Diga o valor de cartas soltas até ficar automático.','Conte um baralho inteiro em menos de 60 segundos (especialistas fazem em cerca de 25).','Conte no ritmo real de uma mesa com vários jogadores.','Acrescente true count, apostas e desvios.']),
  ('cta',),
  ('h2','Contar cartas é legal?'),('p','Contar cartas de cabeça geralmente é legal, pois você só usa informações que todos na mesa veem. Mas cassinos são empresas privadas e podem pedir que um jogador pare de jogar blackjack. As regras variam por país, então confira o que vale onde você joga.')]),
 'basic-strategy':dict(t='Estratégia básica do blackjack: tabela para 6 baralhos explicada',d='A tabela completa de estratégia básica do blackjack para 6 baralhos: mãos duras, macias e pares, com explicações simples e treinador grátis.',h='Estratégia básica do blackjack',b=[
  ('p','A estratégia básica é a decisão matematicamente ideal para cada combinação da sua mão com a carta aberta do dealer. Ela é calculada por simulação em computador e reduz a vantagem da casa para cerca de meio por cento. Você precisa dela antes que contar cartas valha a pena.'),
  ('chart',),
  ('h2','Como ler a tabela'),('ul',['Ache sua mão à esquerda e a carta do dealer no topo.','Mãos <b>duras</b> não têm ás, ou têm um ás que precisa valer 1.','Mãos <b>macias</b> têm um ás que vale 11, por exemplo A+6 = 17 macio.','Confira primeiro os <b>pares</b>, depois as macias e por fim as duras.']),
  ('h2','As regras mais importantes'),('ul',['Sempre separe ases e oitos. Nunca separe dez nem cincos.','Pare com 12–16 duro contra 2–6 do dealer (com 12 peça contra 2 e 3), porque o dealer estoura com frequência.','Peça com 12–16 duro contra 7–A, porque o dealer costuma fazer 17 ou mais.','Dobre 11 contra tudo menos ás, e 10 contra 2–9.','Nunca faça seguro se não estiver contando cartas.']),
  ('cta',),('p','Quando dominar a tabela, siga para <a href="how-to-count-cards.html">contar cartas</a> e os <a href="illustrious-18.html">desvios</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 e Fab 4: desvios do blackjack pelo true count',d='Os desvios de estratégia mais valiosos para contadores: Illustrious 18 e Fab 4, com índices de true count.',h='Illustrious 18 e Fab 4',b=[
  ('p','Contadores não mudam só a aposta. Em certos true counts a melhor jogada também muda. Os <b>Illustrious 18</b> são os dezoito desvios que mais valem, e os <b>Fab 4</b> são quatro desistências extras. Juntos dão a maior parte do valor de mudar a jogada.'),
  ('dev',),
  ('h2','Como usar a tabela'),('p','Ache sua mão e a carta do dealer. Se o true count for igual ou maior que o índice, faça a primeira jogada; senão, a segunda. Os índices valem para Hi-Lo com 6 baralhos e dealer parando no 17 macio.'),
  ('h2','Os mais importantes'),('ul',['<b>Seguro com +3:</b> o desvio individual mais valioso.','<b>16 contra 10:</b> pare com 0 ou mais.','<b>15 contra 10:</b> pare com +4 ou mais.','<b>10 contra 10 e 11 contra A:</b> dobre com contagem alta.']),
  ('cta',),('p','Novo na contagem? Comece por <a href="how-to-count-cards.html">como contar cartas</a>.')]),
 })

C['fr']=dict(
 name='Français',ui=dict(guides='Guides',cta='Entraînez-vous avec 21Mentor',ctasub='Gratuit, directement dans le navigateur. École de comptage, exercices et un coach qui vérifie chaque décision.',open='Ouvrir l’entraîneur',hand='Votre main',up='Carte du croupier',hard='Mains dures',soft='Mains souples',pairs='Paires',H='Tirer',S='Rester',D='Doubler, sinon tirer',Ds='Doubler, sinon rester',P='Séparer',rules='Règles : 6 jeux, le croupier reste sur 17 souple, doubler après séparation autorisé, sans abandon.',act='Action',at='True count',other='Autres guides',disc='21Mentor est une application d’entraînement avec des points virtuels. Ce n’est pas un casino et elle n’utilise jamais d’argent réel.',ins='Assurance',sur='Abandonner',otherwise='sinon',home='Accueil'),
 pages={
 'how-to-count-cards':dict(t='Comment compter les cartes au blackjack : Hi-Lo étape par étape',d='Apprenez à compter les cartes avec le système Hi-Lo : valeurs, running count, true count et mises. Entraîneur gratuit inclus.',h='Comment compter les cartes au blackjack',b=[
  ('p','Compter les cartes n’a rien de magique et ne demande pas de mémoire photographique. Vous gardez un seul nombre en tête et vous l’ajustez à chaque carte distribuée. Quand ce nombre est élevé, les cartes restantes vous sont favorables. Le système le plus populaire est le <b>Hi-Lo</b>, expliqué ici étape par étape.'),
  ('h2','1. Donnez une valeur à chaque carte'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (cartes basses)','<b>7, 8, 9</b> = 0 (neutres)','<b>10, figures, as</b> = −1 (cartes hautes)']),
  ('p','Les cartes basses aident le croupier, les hautes vous aident : plus de blackjacks (payés 3:2), des doubles plus forts et un croupier qui saute plus souvent. Quand des cartes basses sortent du sabot, il reste plus de cartes hautes.'),
  ('h2','2. Tenez le running count'),('p','Commencez à 0 quand le sabot est mélangé. Ajoutez la valeur de chaque carte vue : les vôtres, celles du croupier et des autres joueurs. Ce total est le <b>running count</b>. Un jeu complet donne exactement 0, un bon test.'),
  ('p','Astuce : comptez par paires. Une carte haute et une basse s’annulent, vous ne comptez que le reste.'),
  ('h2','3. Passez au true count'),('p','Un running count de +6 compte beaucoup avec un jeu restant et peu avec six. Divisez le running count par le nombre de jeux restants et supprimez les décimales. C’est le <b>true count</b>. Exemple : running count +9 avec 3 jeux restants donne un true count de +3.'),
  ('p','On estime les jeux restants en regardant le défausse. Avec 2 jeux sur 6 dedans, il en reste environ 4.'),
  ('h2','4. Misez selon le true count'),('p','À true count +1 ou moins, misez le minimum. Quand il monte, augmentez. Une échelle courante : +2 = 2 unités, +3 = 4, +4 = 6, +5 ou plus = 8 unités. C’est de là que vient l’avantage.'),
  ('h2','5. Changez de jeu à certains comptes'),('p','Certaines décisions changent avec le compte, par exemple rester sur 16 contre 10 à true count 0 ou plus, et prendre l’assurance à +3 ou plus. Ce sont les <a href="illustrious-18.html">déviations</a>. Apprenez d’abord la <a href="basic-strategy.html">stratégie de base</a>.'),
  ('h2','Comment s’entraîner'),('ol',['Annoncez la valeur de cartes isolées jusqu’à ce que ce soit automatique.','Comptez un jeu entier en moins de 60 secondes (les experts y arrivent en 25 environ).','Comptez au rythme réel d’une table avec plusieurs joueurs.','Ajoutez le true count, les mises et les déviations.']),
  ('cta',),
  ('h2','Compter les cartes est-il légal ?'),('p','Compter les cartes de tête est en général légal, car vous n’utilisez que des informations visibles par toute la table. Mais les casinos sont des entreprises privées et peuvent demander à un joueur d’arrêter le blackjack. Les règles varient selon les pays, vérifiez celles qui s’appliquent chez vous.')]),
 'basic-strategy':dict(t='Stratégie de base au blackjack : tableau 6 jeux expliqué',d='Le tableau complet de stratégie de base au blackjack pour 6 jeux : mains dures, souples et paires, avec explications simples et entraîneur gratuit.',h='Stratégie de base au blackjack',b=[
  ('p','La stratégie de base est la décision mathématiquement optimale pour chaque combinaison de votre main et de la carte visible du croupier. Calculée par simulation informatique, elle réduit l’avantage de la maison à environ un demi pour cent. Elle est indispensable avant de compter les cartes.'),
  ('chart',),
  ('h2','Comment lire le tableau'),('ul',['Trouvez votre main à gauche et la carte du croupier en haut.','Les mains <b>dures</b> n’ont pas d’as, ou un as qui doit valoir 1.','Les mains <b>souples</b> ont un as qui vaut 11, par exemple A+6 = 17 souple.','Regardez d’abord les <b>paires</b>, puis les souples, puis les dures.']),
  ('h2','Les règles essentielles'),('ul',['Séparez toujours les as et les 8. Ne séparez jamais les 10 ni les 5.','Restez sur 12–16 dur contre 2–6 du croupier (tirez sur 12 contre 2 et 3), car le croupier saute souvent.','Tirez sur 12–16 dur contre 7–A, car le croupier atteint souvent 17 ou plus.','Doublez 11 contre tout sauf l’as, et 10 contre 2–9.','Ne prenez jamais l’assurance si vous ne comptez pas.']),
  ('cta',),('p','Une fois le tableau maîtrisé, passez au <a href="how-to-count-cards.html">comptage des cartes</a> et aux <a href="illustrious-18.html">déviations</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 et Fab 4 : déviations au blackjack selon le true count',d='Les déviations de stratégie les plus rentables pour les compteurs : Illustrious 18 et Fab 4, avec indices de true count.',h='Illustrious 18 et Fab 4',b=[
  ('p','Les compteurs ne changent pas seulement leur mise. À certains true counts, le meilleur coup change aussi. Les <b>Illustrious 18</b> sont les dix-huit déviations les plus rentables, et les <b>Fab 4</b> quatre abandons supplémentaires. Ensemble, elles apportent l’essentiel de la valeur des déviations.'),
  ('dev',),
  ('h2','Comment utiliser le tableau'),('p','Trouvez votre main et la carte du croupier. Si le true count est égal ou supérieur à l’indice, jouez la première action, sinon la seconde. Les indices valent pour le Hi-Lo à 6 jeux, croupier restant sur 17 souple.'),
  ('h2','Les plus importantes'),('ul',['<b>Assurance à +3 :</b> la déviation la plus rentable.','<b>16 contre 10 :</b> restez à 0 ou plus.','<b>15 contre 10 :</b> restez à +4 ou plus.','<b>10 contre 10 et 11 contre A :</b> doublez quand le compte est élevé.']),
  ('cta',),('p','Nouveau dans le comptage ? Commencez par <a href="how-to-count-cards.html">comment compter les cartes</a>.')]),
 })

C['it']=dict(
 name='Italiano',ui=dict(guides='Guide',cta='Allenati con 21Mentor',ctasub='Gratis, direttamente nel browser. Scuola di conteggio, esercizi e un coach che controlla ogni decisione.',open='Apri l’allenatore',hand='La tua mano',up='Carta del banco',hard='Mani hard',soft='Mani soft',pairs='Coppie',H='Carta',S='Stai',D='Raddoppia, altrimenti carta',Ds='Raddoppia, altrimenti stai',P='Dividi',rules='Regole: 6 mazzi, il banco sta su 17 soft, raddoppio dopo divisione consentito, niente resa.',act='Mossa',at='True count',other='Altre guide',disc='21Mentor è un’app di allenamento con punti virtuali. Non è un casinò e non usa mai denaro reale.',ins='Assicurazione',sur='Resa',otherwise='altrimenti',home='Home'),
 pages={
 'how-to-count-cards':dict(t='Come contare le carte a blackjack: Hi-Lo passo dopo passo',d='Impara a contare le carte da zero con il sistema Hi-Lo: valori, running count, true count e puntate. Allenatore gratuito incluso.',h='Come contare le carte a blackjack',b=[
  ('p','Contare le carte non è magia e non serve una memoria fotografica. Tieni a mente un solo numero e lo aggiorni man mano che escono le carte. Quando il numero è alto, le carte rimaste ti favoriscono. Il sistema più diffuso è l’<b>Hi-Lo</b>, e questa guida lo spiega passo dopo passo.'),
  ('h2','1. Dai un valore a ogni carta'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (carte basse)','<b>7, 8, 9</b> = 0 (neutre)','<b>10, figure, assi</b> = −1 (carte alte)']),
  ('p','Le carte basse aiutano il banco, quelle alte aiutano te: più blackjack (pagati 3:2), raddoppi più forti e un banco che sballa più spesso. Quando escono carte basse dal sabot, restano più carte alte.'),
  ('h2','2. Tieni il running count'),('p','Parti da 0 quando il sabot viene mescolato. Somma il valore di ogni carta che vedi: le tue, quelle del banco e degli altri giocatori. Il totale è il <b>running count</b>. Un mazzo intero fa esattamente 0, un ottimo test.'),
  ('p','Consiglio: conta a coppie. Una carta alta e una bassa si annullano, quindi conti solo ciò che avanza.'),
  ('h2','3. Converti in true count'),('p','Un running count di +6 vale molto con un mazzo rimasto e poco con sei. Dividi il running count per i mazzi rimasti ed elimina i decimali. Questo è il <b>true count</b>. Esempio: running count +9 con 3 mazzi rimasti dà true count +3.'),
  ('p','I mazzi rimasti si stimano guardando il porta-scarti. Con 2 mazzi su 6 dentro, ne restano circa 4.'),
  ('h2','4. Punta in base al true count'),('p','Con true count +1 o meno punta il minimo. Quando sale, aumenta. Una scala comune: +2 = 2 unità, +3 = 4, +4 = 6, +5 o più = 8 unità. Da qui nasce il vantaggio.'),
  ('h2','5. Cambia gioco a certi conteggi'),('p','Alcune decisioni cambiano con il conteggio, per esempio stare su 16 contro 10 con true count 0 o più e prendere l’assicurazione da +3 in su. Si chiamano <a href="illustrious-18.html">deviazioni</a>. Prima impara la <a href="basic-strategy.html">strategia di base</a>.'),
  ('h2','Come allenarsi'),('ol',['Di’ il valore di singole carte finché diventa automatico.','Conta un mazzo intero in meno di 60 secondi (gli esperti ci mettono circa 25).','Conta al ritmo reale di un tavolo con più giocatori.','Aggiungi true count, puntate e deviazioni.']),
  ('cta',),
  ('h2','Contare le carte è legale?'),('p','Contare le carte a mente è in genere legale, perché usi solo informazioni visibili a tutto il tavolo. Ma i casinò sono aziende private e possono chiedere a un giocatore di smettere di giocare a blackjack. Le regole variano da paese a paese: verifica quelle che valgono dove giochi.')]),
 'basic-strategy':dict(t='Strategia di base del blackjack: tabella per 6 mazzi spiegata',d='La tabella completa della strategia di base del blackjack per 6 mazzi: mani hard, soft e coppie, con spiegazioni semplici e allenatore gratuito.',h='Strategia di base del blackjack',b=[
  ('p','La strategia di base è la decisione matematicamente migliore per ogni combinazione tra la tua mano e la carta scoperta del banco. È calcolata con simulazioni al computer e riduce il vantaggio del banco a circa mezzo punto percentuale. Ti serve prima che contare le carte abbia senso.'),
  ('chart',),
  ('h2','Come leggere la tabella'),('ul',['Trova la tua mano a sinistra e la carta del banco in alto.','Le mani <b>hard</b> non hanno assi, o hanno un asso che deve valere 1.','Le mani <b>soft</b> hanno un asso che vale 11, per esempio A+6 = 17 soft.','Controlla prima le <b>coppie</b>, poi le soft e infine le hard.']),
  ('h2','Le regole più importanti'),('ul',['Dividi sempre assi e otto. Non dividere mai dieci né cinque.','Stai su 12–16 hard contro 2–6 del banco (con 12 chiedi carta contro 2 e 3), perché il banco sballa spesso.','Chiedi carta su 12–16 hard contro 7–A, perché il banco arriva spesso a 17 o più.','Raddoppia 11 contro tutto tranne l’asso, e 10 contro 2–9.','Non prendere mai l’assicurazione se non conti le carte.']),
  ('cta',),('p','Quando conosci la tabella, passa al <a href="how-to-count-cards.html">conteggio delle carte</a> e alle <a href="illustrious-18.html">deviazioni</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 e Fab 4: deviazioni del blackjack in base al true count',d='Le deviazioni di strategia più preziose per chi conta le carte: Illustrious 18 e Fab 4, con gli indici di true count.',h='Illustrious 18 e Fab 4',b=[
  ('p','Chi conta le carte non cambia solo la puntata. A certi true count cambia anche la mossa migliore. Le <b>Illustrious 18</b> sono le diciotto deviazioni che valgono di più, e le <b>Fab 4</b> sono quattro rese in più. Insieme danno la maggior parte del valore delle deviazioni.'),
  ('dev',),
  ('h2','Come usare la tabella'),('p','Trova la tua mano e la carta del banco. Se il true count è uguale o superiore all’indice, fai la prima mossa, altrimenti la seconda. Gli indici valgono per Hi-Lo con 6 mazzi e banco che sta su 17 soft.'),
  ('h2','Le più importanti'),('ul',['<b>Assicurazione a +3:</b> la singola deviazione più preziosa.','<b>16 contro 10:</b> stai da 0 in su.','<b>15 contro 10:</b> stai da +4 in su.','<b>10 contro 10 e 11 contro A:</b> raddoppia con conteggio alto.']),
  ('cta',),('p','Nuovo al conteggio? Inizia da <a href="how-to-count-cards.html">come contare le carte</a>.')]),
 })

C['nl']=dict(
 name='Nederlands',ui=dict(guides='Gidsen',cta='Oefen in 21Mentor',ctasub='Gratis, direct in je browser. Telschool, oefeningen en een coach die elke beslissing controleert.',open='Open de trainer',hand='Jouw hand',up='Kaart van de dealer',hard='Harde handen',soft='Zachte handen',pairs='Paren',H='Kaart',S='Passen',D='Verdubbelen, anders kaart',Ds='Verdubbelen, anders passen',P='Splitsen',rules='Regels: 6 decks, dealer past op zachte 17, verdubbelen na splitsen toegestaan, geen surrender.',act='Zet',at='True count',other='Meer gidsen',disc='21Mentor is een trainingsapp met virtuele punten. Het is geen casino en gebruikt nooit echt geld.',ins='Verzekering',sur='Opgeven',otherwise='anders',home='Home'),
 pages={
 'how-to-count-cards':dict(t='Kaarten tellen bij blackjack: Hi-Lo stap voor stap',d='Leer kaarten tellen vanaf nul met het Hi-Lo-systeem: kaartwaarden, running count, true count en inzetten. Gratis trainer inbegrepen.',h='Kaarten tellen bij blackjack',b=[
  ('p','Kaarten tellen is geen magie en je hebt geen fotografisch geheugen nodig. Je houdt één getal in je hoofd en past het aan terwijl de kaarten worden gedeeld. Is het getal hoog, dan zijn de overgebleven kaarten in jouw voordeel. Het populairste systeem is <b>Hi-Lo</b>, en deze gids neemt je er stap voor stap doorheen.'),
  ('h2','1. Geef elke kaart een waarde'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (lage kaarten)','<b>7, 8, 9</b> = 0 (neutraal)','<b>10, plaatjes, azen</b> = −1 (hoge kaarten)']),
  ('p','Lage kaarten helpen de dealer, hoge kaarten helpen jou: meer blackjacks (3:2 uitbetaald), sterkere verdubbelingen en een dealer die vaker kapotgaat. Als lage kaarten uit de shoe verdwijnen, blijven er meer hoge over.'),
  ('h2','2. Houd de running count bij'),('p','Begin bij 0 als de shoe geschud wordt. Tel de waarde op van elke kaart die je ziet: die van jou, de dealer en de andere spelers. Dat totaal is de <b>running count</b>. Een heel deck komt precies op 0 uit, een goede zelftest.'),
  ('p','Tip: tel in paren. Een hoge en een lage kaart heffen elkaar op, dus je telt alleen wat overblijft.'),
  ('h2','3. Reken om naar true count'),('p','Een running count van +6 betekent veel met één deck over en weinig met zes. Deel de running count door het aantal resterende decks en laat de decimalen weg. Dat is de <b>true count</b>. Voorbeeld: running count +9 met 3 decks over geeft true count +3.'),
  ('p','Het aantal resterende decks schat je door naar de discard tray te kijken. Liggen daar 2 van de 6 decks, dan zijn er nog ongeveer 4.'),
  ('h2','4. Zet in volgens de true count'),('p','Bij true count +1 of lager zet je het minimum in. Stijgt de telling, dan verhoog je. Een gangbare schaal: +2 = 2 eenheden, +3 = 4, +4 = 6, +5 of meer = 8 eenheden. Daar komt het voordeel vandaan.'),
  ('h2','5. Speel anders bij bepaalde tellingen'),('p','Sommige beslissingen veranderen met de telling, zoals passen op 16 tegen 10 bij true count 0 of hoger, en verzekeren bij +3 of hoger. Dit zijn <a href="illustrious-18.html">afwijkingen</a>. Leer eerst de <a href="basic-strategy.html">basisstrategie</a>.'),
  ('h2','Zo oefen je'),('ol',['Noem de waarde van losse kaarten tot het automatisch gaat.','Tel een heel deck af in minder dan 60 seconden (experts doen het in ongeveer 25).','Tel in echt tafeltempo met meerdere spelers.','Voeg true count, inzetten en afwijkingen toe.']),
  ('cta',),
  ('h2','Is kaarten tellen legaal?'),('p','Kaarten tellen in je hoofd is meestal legaal, want je gebruikt alleen informatie die iedereen aan tafel ziet. Casino’s zijn wel private bedrijven en kunnen een speler vragen te stoppen met blackjack. De regels verschillen per land, dus controleer wat geldt waar jij speelt.')]),
 'basic-strategy':dict(t='Blackjack basisstrategie: tabel voor 6 decks met uitleg',d='De complete blackjack basisstrategie voor 6 decks: harde handen, zachte handen en paren, eenvoudig uitgelegd, met gratis trainer.',h='Blackjack basisstrategie',b=[
  ('p','De basisstrategie is de wiskundig beste beslissing voor elke combinatie van jouw hand en de open kaart van de dealer. Ze is berekend met computersimulaties en verlaagt het huisvoordeel tot ongeveer een half procent. Je hebt haar nodig voordat kaarten tellen iets oplevert.'),
  ('chart',),
  ('h2','Zo lees je de tabel'),('ul',['Zoek je hand links en de kaart van de dealer bovenaan.','<b>Harde</b> handen hebben geen aas, of een aas die als 1 moet tellen.','<b>Zachte</b> handen hebben een aas die als 11 telt, bijvoorbeeld A+6 = zachte 17.','Kijk eerst naar <b>paren</b>, dan zachte en dan harde handen.']),
  ('h2','De belangrijkste regels'),('ul',['Splits altijd azen en achten. Splits nooit tienen of vijven.','Pas op harde 12–16 tegen 2–6 van de dealer (12 neemt een kaart tegen 2 en 3), want de dealer gaat vaak kapot.','Neem een kaart op harde 12–16 tegen 7–A, want de dealer haalt vaak 17 of meer.','Verdubbel 11 tegen alles behalve een aas, en 10 tegen 2–9.','Neem nooit verzekering als je geen kaarten telt.']),
  ('cta',),('p','Ken je de tabel, ga dan verder met <a href="how-to-count-cards.html">kaarten tellen</a> en <a href="illustrious-18.html">afwijkingen</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 en Fab 4: blackjack-afwijkingen per true count',d='De waardevolste strategieafwijkingen voor kaartentellers: Illustrious 18 en Fab 4, met true count-indexen.',h='Illustrious 18 en Fab 4',b=[
  ('p','Kaartentellers veranderen niet alleen hun inzet. Bij bepaalde true counts verandert ook de beste zet. De <b>Illustrious 18</b> zijn de achttien afwijkingen die het meest waard zijn, en de <b>Fab 4</b> zijn vier extra keren opgeven. Samen leveren ze het grootste deel van de waarde van afwijkingen.'),
  ('dev',),
  ('h2','Zo gebruik je de tabel'),('p','Zoek je hand en de kaart van de dealer. Is de true count gelijk aan of hoger dan de index, doe dan de eerste zet, anders de tweede. De indexen gelden voor Hi-Lo met 6 decks waarbij de dealer past op zachte 17.'),
  ('h2','De belangrijkste'),('ul',['<b>Verzekering bij +3:</b> de waardevolste afwijking.','<b>16 tegen 10:</b> passen bij 0 of hoger.','<b>15 tegen 10:</b> passen bij +4 of hoger.','<b>10 tegen 10 en 11 tegen A:</b> verdubbelen bij een hoge telling.']),
  ('cta',),('p','Nieuw met tellen? Begin met <a href="how-to-count-cards.html">kaarten tellen</a>.')]),
 })

C['pl']=dict(
 name='Polski',ui=dict(guides='Poradniki',cta='Ćwicz w 21Mentor',ctasub='Za darmo, prosto w przeglądarce. Szkoła liczenia, ćwiczenia i trener, który sprawdza każdą decyzję.',open='Otwórz trenera',hand='Twoja ręka',up='Karta krupiera',hard='Twarde ręce',soft='Miękkie ręce',pairs='Pary',H='Dobierz',S='Stój',D='Podwój, inaczej dobierz',Ds='Podwój, inaczej stój',P='Rozdziel',rules='Zasady: 6 talii, krupier stoi na miękkiej 17, podwojenie po rozdzieleniu dozwolone, bez poddania.',act='Ruch',at='True count',other='Więcej poradników',disc='21Mentor to aplikacja treningowa z wirtualnymi punktami. To nie jest kasyno i nigdy nie używa prawdziwych pieniędzy.',ins='Ubezpieczenie',sur='Poddaj się',otherwise='inaczej',home='Start'),
 pages={
 'how-to-count-cards':dict(t='Jak liczyć karty w blackjacku: Hi-Lo krok po kroku',d='Naucz się liczyć karty od podstaw systemem Hi-Lo: wartości kart, running count, true count i stawki. Darmowy trener w zestawie.',h='Jak liczyć karty w blackjacku',b=[
  ('p','Liczenie kart to nie magia i nie potrzebujesz pamięci fotograficznej. Trzymasz w głowie jedną liczbę i zmieniasz ją, gdy karty są rozdawane. Gdy liczba jest wysoka, pozostałe karty działają na twoją korzyść. Najpopularniejszy system to <b>Hi-Lo</b>, a ten poradnik prowadzi przez niego krok po kroku.'),
  ('h2','1. Nadaj każdej karcie wartość'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (niskie karty)','<b>7, 8, 9</b> = 0 (neutralne)','<b>10, figury, asy</b> = −1 (wysokie karty)']),
  ('p','Niskie karty pomagają krupierowi, wysokie pomagają tobie: dają więcej blackjacków (płatnych 3:2), mocniejsze podwojenia i sprawiają, że krupier częściej przebija. Gdy niskie karty opuszczają but, zostaje więcej wysokich.'),
  ('h2','2. Prowadź running count'),('p','Zacznij od 0, gdy but jest tasowany. Dodawaj wartość każdej widzianej karty: twoich, krupiera i innych graczy. Ta suma to <b>running count</b>. Cała talia daje dokładnie 0, co jest dobrym testem.'),
  ('p','Wskazówka: licz parami. Wysoka i niska karta się znoszą, więc liczysz tylko resztę.'),
  ('h2','3. Przelicz na true count'),('p','Running count +6 znaczy dużo przy jednej pozostałej talii i mało przy sześciu. Podziel running count przez liczbę pozostałych talii i odrzuć część dziesiętną. To jest <b>true count</b>. Przykład: running count +9 przy 3 taliach daje true count +3.'),
  ('p','Pozostałe talie szacujesz, patrząc na tackę z odrzuconymi kartami. Jeśli leżą tam 2 z 6 talii, zostały około 4.'),
  ('h2','4. Obstawiaj według true count'),('p','Przy true count +1 lub niższym stawiaj minimum. Gdy rośnie, podnoś stawkę. Popularna skala: +2 = 2 jednostki, +3 = 4, +4 = 6, +5 lub więcej = 8 jednostek. Stąd bierze się przewaga.'),
  ('h2','5. Zmieniaj grę przy pewnych wartościach'),('p','Niektóre decyzje zmieniają się z liczeniem, na przykład stanie na 16 przeciw 10 przy true count 0 lub wyższym oraz ubezpieczenie od +3. To są <a href="illustrious-18.html">odchylenia</a>. Najpierw naucz się <a href="basic-strategy.html">strategii podstawowej</a>.'),
  ('h2','Jak ćwiczyć'),('ol',['Podawaj wartość pojedynczych kart, aż stanie się to automatyczne.','Przelicz całą talię w mniej niż 60 sekund (eksperci robią to w około 25).','Licz w prawdziwym tempie stołu z kilkoma graczami.','Dodaj true count, stawki i odchylenia.']),
  ('cta',),
  ('h2','Czy liczenie kart jest legalne?'),('p','Liczenie kart w pamięci jest zwykle legalne, bo korzystasz tylko z informacji, które widzi cały stół. Kasyna to jednak prywatne firmy i mogą poprosić gracza, by przestał grać w blackjacka. Przepisy różnią się w zależności od kraju, więc sprawdź, co obowiązuje tam, gdzie grasz.')]),
 'basic-strategy':dict(t='Strategia podstawowa w blackjacku: tabela dla 6 talii z objaśnieniami',d='Pełna tabela strategii podstawowej w blackjacku dla 6 talii: twarde ręce, miękkie ręce i pary, z prostymi objaśnieniami i darmowym trenerem.',h='Strategia podstawowa w blackjacku',b=[
  ('p','Strategia podstawowa to matematycznie najlepsza decyzja dla każdej kombinacji twojej ręki i odkrytej karty krupiera. Wyliczono ją w symulacjach komputerowych i obniża przewagę kasyna do około pół procenta. Potrzebujesz jej, zanim liczenie kart będzie coś warte.'),
  ('chart',),
  ('h2','Jak czytać tabelę'),('ul',['Znajdź swoją rękę po lewej, a kartę krupiera u góry.','<b>Twarde</b> ręce nie mają asa albo mają asa, który musi liczyć się jako 1.','<b>Miękkie</b> ręce mają asa liczonego jako 11, np. A+6 = miękka 17.','Najpierw sprawdź <b>pary</b>, potem miękkie, na końcu twarde.']),
  ('h2','Najważniejsze zasady'),('ul',['Zawsze rozdzielaj asy i ósemki. Nigdy nie rozdzielaj dziesiątek ani piątek.','Stój na twardych 12–16 przeciw 2–6 krupiera (z 12 dobieraj przeciw 2 i 3), bo krupier często przebija.','Dobieraj na twardych 12–16 przeciw 7–A, bo krupier często osiąga 17 lub więcej.','Podwajaj 11 przeciw wszystkiemu poza asem, a 10 przeciw 2–9.','Nigdy nie bierz ubezpieczenia, jeśli nie liczysz kart.']),
  ('cta',),('p','Gdy znasz tabelę, kolejny krok to <a href="how-to-count-cards.html">liczenie kart</a> i <a href="illustrious-18.html">odchylenia</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 i Fab 4: odchylenia w blackjacku według true count',d='Najcenniejsze odchylenia od strategii dla liczących karty: Illustrious 18 i Fab 4 z indeksami true count.',h='Illustrious 18 i Fab 4',b=[
  ('p','Liczący karty zmieniają nie tylko stawkę. Przy pewnych wartościach true count zmienia się też najlepszy ruch. <b>Illustrious 18</b> to osiemnaście najcenniejszych odchyleń, a <b>Fab 4</b> to cztery dodatkowe poddania. Razem dają większość wartości z odchyleń.'),
  ('dev',),
  ('h2','Jak korzystać z tabeli'),('p','Znajdź swoją rękę i kartę krupiera. Jeśli true count jest równy indeksowi lub wyższy, wykonaj pierwszy ruch, w przeciwnym razie drugi. Indeksy dotyczą Hi-Lo przy 6 taliach, gdy krupier stoi na miękkiej 17.'),
  ('h2','Najważniejsze'),('ul',['<b>Ubezpieczenie od +3:</b> najcenniejsze pojedyncze odchylenie.','<b>16 przeciw 10:</b> stój od 0 wzwyż.','<b>15 przeciw 10:</b> stój od +4 wzwyż.','<b>10 przeciw 10 i 11 przeciw A:</b> podwajaj przy wysokim liczeniu.']),
  ('cta',),('p','Dopiero zaczynasz? Zacznij od <a href="how-to-count-cards.html">liczenia kart</a>.')]),
 })

C['tr']=dict(
 name='Türkçe',ui=dict(guides='Rehberler',cta='21Mentor ile çalış',ctasub='Ücretsiz, doğrudan tarayıcıda. Sayma Okulu, alıştırmalar ve her kararını kontrol eden bir koç.',open='Eğitmeni aç',hand='Elin',up='Krupiyenin kartı',hard='Sert eller',soft='Yumuşak eller',pairs='Çiftler',H='Kart çek',S='Dur',D='İkiye katla, olmazsa kart çek',Ds='İkiye katla, olmazsa dur',P='Böl',rules='Kurallar: 6 deste, krupiye yumuşak 17’de durur, bölmeden sonra ikiye katlama serbest, teslim olma yok.',act='Hamle',at='True count',other='Diğer rehberler',disc='21Mentor sanal puanlarla çalışan bir eğitim uygulamasıdır. Kumarhane değildir ve asla gerçek para kullanmaz.',ins='Sigorta',sur='Teslim ol',otherwise='değilse',home='Ana sayfa'),
 pages={
 'how-to-count-cards':dict(t='Blackjack’te kart sayma: adım adım Hi-Lo',d='Hi-Lo sistemiyle kart saymayı sıfırdan öğren: kart değerleri, running count, true count ve bahisler. Ücretsiz eğitmen dahil.',h='Blackjack’te kart nasıl sayılır',b=[
  ('p','Kart saymak sihir değildir ve fotoğrafik hafıza gerektirmez. Aklında tek bir sayı tutar ve kartlar dağıtıldıkça onu güncellersin. Sayı yüksekken kalan kartlar senin lehinedir. En popüler sistem <b>Hi-Lo</b>’dur ve bu rehber onu adım adım anlatır.'),
  ('h2','1. Her karta bir değer ver'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (düşük kartlar)','<b>7, 8, 9</b> = 0 (nötr)','<b>10, resimli kartlar, as</b> = −1 (yüksek kartlar)']),
  ('p','Düşük kartlar krupiyeye, yüksek kartlar sana yardım eder: daha çok blackjack (3:2 ödenir), daha güçlü ikiye katlamalar ve krupiyenin daha sık patlaması. Düşük kartlar ayakkabıdan çıktıkça geriye daha çok yüksek kart kalır.'),
  ('h2','2. Running count tut'),('p','Ayakkabı karıldığında 0’dan başla. Gördüğün her kartın değerini ekle: seninkiler, krupiyeninki ve diğer oyuncularınki. Bu toplam <b>running count</b>’tur. Bütün bir deste tam olarak 0 eder, iyi bir kendini sınama yöntemi.'),
  ('p','İpucu: çiftler hâlinde say. Bir yüksek ve bir düşük kart birbirini götürür, yalnızca artanı sayarsın.'),
  ('h2','3. True count’a çevir'),('p','+6’lık bir running count, bir deste kaldığında çok, altı deste kaldığında az şey ifade eder. Running count’u kalan deste sayısına böl ve ondalıkları at. Bu <b>true count</b>’tur. Örnek: 3 deste kalmışken running count +9 ise true count +3 olur.'),
  ('p','Kalan desteleri atılan kartlar kutusuna bakarak tahmin edersin. Orada 6 destenin 2’si varsa yaklaşık 4 deste kalmıştır.'),
  ('h2','4. True count’a göre bahis yap'),('p','True count +1 veya altındayken en düşük bahsi koy. Yükseldikçe bahsi artır. Yaygın bir basamak: +2 = 2 birim, +3 = 4, +4 = 6, +5 ve üzeri = 8 birim. Avantaj buradan gelir.'),
  ('h2','5. Belirli sayılarda oyunu değiştir'),('p','Bazı kararlar sayıya göre değişir; örneğin true count 0 veya üzerindeyken 10’a karşı 16’da durmak ve +3 veya üzerinde sigorta almak. Bunlara <a href="illustrious-18.html">sapmalar</a> denir. Önce <a href="basic-strategy.html">temel stratejiyi</a> öğren.'),
  ('h2','Nasıl çalışılır'),('ol',['Tek tek kartların değerini otomatikleşene kadar söyle.','Bütün bir desteyi 60 saniyenin altında say (uzmanlar yaklaşık 25 saniyede yapar).','Birkaç oyunculu gerçek masa hızında say.','True count, bahisler ve sapmaları ekle.']),
  ('cta',),
  ('h2','Kart saymak yasal mı?'),('p','Kartları akılda saymak genellikle yasaldır, çünkü yalnızca masadaki herkesin gördüğü bilgileri kullanırsın. Ancak kumarhaneler özel işletmelerdir ve bir oyuncudan blackjack oynamayı bırakmasını isteyebilir. Kurallar ülkeden ülkeye değişir, oynadığın yerde neyin geçerli olduğunu kontrol et.')]),
 'basic-strategy':dict(t='Blackjack temel strateji tablosu (6 deste) ve açıklamalar',d='6 deste için eksiksiz blackjack temel strateji tablosu: sert eller, yumuşak eller ve çiftler, basit açıklamalar ve ücretsiz eğitmenle.',h='Blackjack temel strateji',b=[
  ('p','Temel strateji, elin ile krupiyenin açık kartının her kombinasyonu için matematiksel olarak en iyi karardır. Bilgisayar simülasyonlarıyla hesaplanır ve kasa avantajını yaklaşık yüzde yarıma indirir. Kart saymanın işe yaraması için önce buna ihtiyacın var.'),
  ('chart',),
  ('h2','Tablo nasıl okunur'),('ul',['Elini solda, krupiyenin kartını üstte bul.','<b>Sert</b> ellerde as yoktur ya da as 1 sayılmak zorundadır.','<b>Yumuşak</b> ellerde 11 sayılan bir as vardır, örneğin A+6 = yumuşak 17.','Önce <b>çiftlere</b>, sonra yumuşak, en son sert ellere bak.']),
  ('h2','En önemli kurallar'),('ul',['Asları ve sekizleri her zaman böl. Onluları ve beşleri asla bölme.','Krupiyenin 2–6’sına karşı sert 12–16’da dur (12, 2 ve 3’e karşı kart çeker), çünkü krupiye sık patlar.','7–A’ya karşı sert 12–16’da kart çek, çünkü krupiye sık sık 17 veya üzerine ulaşır.','11’i as hariç her karta karşı, 10’u 2–9’a karşı ikiye katla.','Kart saymıyorsan asla sigorta alma.']),
  ('cta',),('p','Tabloyu öğrendiğinde sıradaki adım <a href="how-to-count-cards.html">kart sayma</a> ve <a href="illustrious-18.html">sapmalar</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 ve Fab 4: true count’a göre blackjack sapmaları',d='Kart sayanlar için en değerli strateji sapmaları: true count endeksleriyle Illustrious 18 ve Fab 4.',h='Illustrious 18 ve Fab 4',b=[
  ('p','Kart sayanlar yalnızca bahsi değiştirmez. Belirli true count değerlerinde en iyi hamle de değişir. <b>Illustrious 18</b> en değerli on sekiz sapmadır, <b>Fab 4</b> ise dört ek teslim olma durumudur. Birlikte sapmaların değerinin çoğunu sağlarlar.'),
  ('dev',),
  ('h2','Tablo nasıl kullanılır'),('p','Elini ve krupiyenin kartını bul. True count endekse eşit veya ondan yüksekse ilk hamleyi, değilse ikincisini yap. Endeksler 6 desteli, krupiyenin yumuşak 17’de durduğu Hi-Lo içindir.'),
  ('h2','En önemlileri'),('ul',['<b>+3’te sigorta:</b> tek başına en değerli sapma.','<b>10’a karşı 16:</b> 0 ve üzerinde dur.','<b>10’a karşı 15:</b> +4 ve üzerinde dur.','<b>10’a karşı 10 ve A’ya karşı 11:</b> sayı yüksekken ikiye katla.']),
  ('cta',),('p','Saymaya yeni mi başlıyorsun? <a href="how-to-count-cards.html">Kart nasıl sayılır</a> ile başla.')]),
 })

C['id']=dict(
 name='Bahasa Indonesia',ui=dict(guides='Panduan',cta='Berlatih di 21Mentor',ctasub='Gratis, langsung di browser. Sekolah Hitung, latihan, dan pelatih yang memeriksa setiap keputusan.',open='Buka pelatih',hand='Tanganmu',up='Kartu dealer',hard='Tangan hard',soft='Tangan soft',pairs='Pasangan',H='Hit',S='Stand',D='Double, jika tidak hit',Ds='Double, jika tidak stand',P='Split',rules='Aturan: 6 dek, dealer stand di soft 17, double setelah split diizinkan, tanpa surrender.',act='Langkah',at='True count',other='Panduan lain',disc='21Mentor adalah aplikasi latihan dengan poin virtual. Ini bukan kasino dan tidak pernah memakai uang sungguhan.',ins='Asuransi',sur='Surrender',otherwise='jika tidak',home='Beranda'),
 pages={
 'how-to-count-cards':dict(t='Cara menghitung kartu di blackjack: Hi-Lo langkah demi langkah',d='Belajar menghitung kartu dari nol dengan sistem Hi-Lo: nilai kartu, running count, true count, dan taruhan. Termasuk pelatih gratis.',h='Cara menghitung kartu di blackjack',b=[
  ('p','Menghitung kartu bukan sihir dan tidak butuh ingatan fotografis. Kamu cukup menyimpan satu angka di kepala dan menyesuaikannya saat kartu dibagikan. Saat angkanya tinggi, kartu yang tersisa menguntungkanmu. Sistem paling populer adalah <b>Hi-Lo</b>, dan panduan ini menjelaskannya langkah demi langkah.'),
  ('h2','1. Beri nilai pada setiap kartu'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (kartu rendah)','<b>7, 8, 9</b> = 0 (netral)','<b>10, J, Q, K, A</b> = −1 (kartu tinggi)']),
  ('p','Kartu rendah membantu dealer, kartu tinggi membantumu: lebih banyak blackjack (dibayar 3:2), double lebih kuat, dan dealer lebih sering bust. Saat kartu rendah keluar dari shoe, kartu tinggi yang tersisa makin banyak.'),
  ('h2','2. Simpan running count'),('p','Mulai dari 0 saat shoe dikocok. Tambahkan nilai setiap kartu yang kamu lihat: kartumu, kartu dealer, dan kartu pemain lain. Totalnya adalah <b>running count</b>. Satu dek penuh berjumlah tepat 0, tes yang bagus.'),
  ('p','Tips: hitung berpasangan. Satu kartu tinggi dan satu rendah saling meniadakan, jadi kamu hanya menghitung sisanya.'),
  ('h2','3. Ubah ke true count'),('p','Running count +6 berarti banyak jika tersisa satu dek dan sedikit jika tersisa enam. Bagi running count dengan jumlah dek tersisa dan buang desimalnya. Itulah <b>true count</b>. Contoh: running count +9 dengan 3 dek tersisa memberi true count +3.'),
  ('p','Jumlah dek tersisa diperkirakan dengan melihat wadah kartu buangan. Jika ada 2 dari 6 dek di sana, tersisa sekitar 4.'),
  ('h2','4. Bertaruh sesuai true count'),('p','Pada true count +1 atau lebih rendah, pasang taruhan minimum. Saat naik, naikkan taruhan. Skala umum: +2 = 2 unit, +3 = 4, +4 = 6, +5 atau lebih = 8 unit. Dari sinilah keunggulan datang.'),
  ('h2','5. Ubah permainan pada hitungan tertentu'),('p','Beberapa keputusan berubah sesuai hitungan, misalnya stand di 16 melawan 10 pada true count 0 atau lebih, dan ambil asuransi pada +3 atau lebih. Ini disebut <a href="illustrious-18.html">deviasi</a>. Pelajari <a href="basic-strategy.html">strategi dasar</a> dulu.'),
  ('h2','Cara berlatih'),('ol',['Sebutkan nilai kartu satu per satu sampai otomatis.','Hitung satu dek penuh dalam kurang dari 60 detik (ahli bisa sekitar 25 detik).','Hitung dengan kecepatan meja sungguhan bersama beberapa pemain.','Tambahkan true count, taruhan, dan deviasi.']),
  ('cta',),
  ('h2','Apakah menghitung kartu legal?'),('p','Menghitung kartu di kepala umumnya legal, karena kamu hanya memakai informasi yang dilihat semua orang di meja. Namun kasino adalah usaha swasta dan bisa meminta pemain berhenti bermain blackjack. Aturan berbeda di tiap negara, jadi periksa yang berlaku di tempatmu.')]),
 'basic-strategy':dict(t='Tabel strategi dasar blackjack (6 dek) beserta penjelasan',d='Tabel lengkap strategi dasar blackjack untuk 6 dek: tangan hard, soft, dan pasangan, dengan penjelasan sederhana dan pelatih gratis.',h='Strategi dasar blackjack',b=[
  ('p','Strategi dasar adalah keputusan terbaik secara matematis untuk setiap kombinasi tanganmu dan kartu terbuka dealer. Dihitung lewat simulasi komputer, strategi ini menekan keunggulan bandar hingga sekitar setengah persen. Kamu memerlukannya sebelum menghitung kartu ada gunanya.'),
  ('chart',),
  ('h2','Cara membaca tabel'),('ul',['Cari tanganmu di kiri dan kartu dealer di atas.','Tangan <b>hard</b> tidak punya As, atau punya As yang harus bernilai 1.','Tangan <b>soft</b> punya As bernilai 11, misalnya A+6 = soft 17.','Periksa <b>pasangan</b> dulu, lalu soft, lalu hard.']),
  ('h2','Aturan terpenting'),('ul',['Selalu split As dan 8. Jangan pernah split 10 atau 5.','Stand di hard 12–16 melawan 2–6 dealer (12 hit melawan 2 dan 3), karena dealer sering bust.','Hit di hard 12–16 melawan 7–A, karena dealer sering mencapai 17 atau lebih.','Double 11 melawan semua kecuali As, dan 10 melawan 2–9.','Jangan pernah ambil asuransi jika tidak menghitung kartu.']),
  ('cta',),('p','Setelah hafal tabel, langkah berikutnya adalah <a href="how-to-count-cards.html">menghitung kartu</a> dan <a href="illustrious-18.html">deviasi</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 dan Fab 4: deviasi blackjack berdasarkan true count',d='Deviasi strategi paling berharga bagi penghitung kartu: Illustrious 18 dan Fab 4 dengan indeks true count.',h='Illustrious 18 dan Fab 4',b=[
  ('p','Penghitung kartu tidak hanya mengubah taruhan. Pada true count tertentu, langkah terbaik juga berubah. <b>Illustrious 18</b> adalah delapan belas deviasi paling berharga, dan <b>Fab 4</b> adalah empat surrender tambahan. Bersama-sama keduanya memberi sebagian besar nilai dari deviasi.'),
  ('dev',),
  ('h2','Cara memakai tabel'),('p','Cari tanganmu dan kartu dealer. Jika true count sama dengan atau lebih tinggi dari indeks, lakukan langkah pertama, jika tidak lakukan yang kedua. Indeks berlaku untuk Hi-Lo dengan 6 dek dan dealer stand di soft 17.'),
  ('h2','Yang terpenting'),('ul',['<b>Asuransi pada +3:</b> deviasi tunggal paling berharga.','<b>16 melawan 10:</b> stand pada 0 atau lebih.','<b>15 melawan 10:</b> stand pada +4 atau lebih.','<b>10 melawan 10 dan 11 melawan A:</b> double saat hitungan tinggi.']),
  ('cta',),('p','Baru belajar menghitung? Mulai dari <a href="how-to-count-cards.html">cara menghitung kartu</a>.')]),
 })

C['ru']=dict(
 name='Русский',ui=dict(guides='Гайды',cta='Тренируйтесь в 21Mentor',ctasub='Бесплатно, прямо в браузере. Школа счёта, упражнения и коуч, который проверяет каждое решение.',open='Открыть тренажёр',hand='Ваша рука',up='Карта дилера',hard='Жёсткие руки',soft='Мягкие руки',pairs='Пары',H='Взять',S='Стоп',D='Удвоить, иначе взять',Ds='Удвоить, иначе стоп',P='Сплит',rules='Правила: 6 колод, дилер останавливается на мягких 17, удвоение после сплита разрешено, без сдачи.',act='Действие',at='True count',other='Другие гайды',disc='21Mentor — тренировочное приложение с виртуальными очками. Это не казино, и в нём никогда не используются реальные деньги.',ins='Страховка',sur='Сдаться',otherwise='иначе',home='Главная'),
 pages={
 'how-to-count-cards':dict(t='Как считать карты в блэкджеке: Hi-Lo шаг за шагом',d='Научитесь считать карты с нуля по системе Hi-Lo: значения карт, running count, true count и ставки. Бесплатный тренажёр внутри.',h='Как считать карты в блэкджеке',b=[
  ('p','Подсчёт карт — не магия, и фотографическая память не нужна. Вы держите в голове одно число и меняете его по мере раздачи. Когда число высокое, оставшиеся карты в вашу пользу. Самая популярная система — <b>Hi-Lo</b>, и этот гайд проведёт вас через неё шаг за шагом.'),
  ('h2','1. Дайте каждой карте значение'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (младшие карты)','<b>7, 8, 9</b> = 0 (нейтральные)','<b>10, картинки, тузы</b> = −1 (старшие карты)']),
  ('p','Младшие карты помогают дилеру, старшие — вам: больше блэкджеков (выплата 3:2), сильнее удвоения, и дилер чаще перебирает. Когда младшие карты уходят из шуза, в нём остаётся больше старших.'),
  ('h2','2. Ведите running count'),('p','Начните с 0, когда шуз перетасован. Прибавляйте значение каждой увиденной карты: ваших, дилера и других игроков. Эта сумма — <b>running count</b>. Полная колода даёт ровно 0, хорошая самопроверка.'),
  ('p','Совет: считайте парами. Старшая и младшая карта взаимно гасятся, считать нужно только остаток.'),
  ('h2','3. Переведите в true count'),('p','Running count +6 значит много, когда осталась одна колода, и мало, когда шесть. Разделите running count на число оставшихся колод и отбросьте дробную часть. Это <b>true count</b>. Пример: running count +9 при 3 оставшихся колодах даёт true count +3.'),
  ('p','Оставшиеся колоды оценивают по лотку для сброса. Если там 2 из 6 колод, осталось около 4.'),
  ('h2','4. Ставьте по true count'),('p','При true count +1 и ниже ставьте минимум. Когда счёт растёт, повышайте ставку. Распространённая шкала: +2 = 2 единицы, +3 = 4, +4 = 6, +5 и выше = 8 единиц. Отсюда и берётся преимущество.'),
  ('h2','5. Меняйте игру при определённом счёте'),('p','Некоторые решения зависят от счёта: например, стоять на 16 против 10 при true count 0 и выше и брать страховку при +3 и выше. Это <a href="illustrious-18.html">отклонения</a>. Сначала выучите <a href="basic-strategy.html">базовую стратегию</a>.'),
  ('h2','Как тренироваться'),('ol',['Называйте значение отдельных карт, пока это не станет автоматическим.','Просчитайте целую колоду быстрее 60 секунд (эксперты справляются примерно за 25).','Считайте в реальном темпе стола с несколькими игроками.','Добавьте true count, ставки и отклонения.']),
  ('cta',),
  ('h2','Законен ли подсчёт карт?'),('p','Считать карты в уме, как правило, законно: вы пользуетесь только информацией, которую видит весь стол. Но казино — частные компании и могут попросить игрока прекратить играть в блэкджек. Правила различаются по странам, поэтому уточните, что действует там, где вы играете.')]),
 'basic-strategy':dict(t='Базовая стратегия блэкджека: таблица для 6 колод с объяснениями',d='Полная таблица базовой стратегии блэкджека для 6 колод: жёсткие и мягкие руки и пары, с простыми объяснениями и бесплатным тренажёром.',h='Базовая стратегия блэкджека',b=[
  ('p','Базовая стратегия — математически лучшее решение для каждой комбинации вашей руки и открытой карты дилера. Она рассчитана компьютерным моделированием и снижает преимущество казино примерно до половины процента. Без неё подсчёт карт ничего не даст.'),
  ('chart',),
  ('h2','Как читать таблицу'),('ul',['Найдите свою руку слева, а карту дилера сверху.','В <b>жёстких</b> руках нет туза, или туз обязан считаться за 1.','В <b>мягких</b> руках есть туз, который считается за 11, например A+6 = мягкие 17.','Сначала проверьте <b>пары</b>, затем мягкие руки, затем жёсткие.']),
  ('h2','Главные правила'),('ul',['Всегда сплитуйте тузы и восьмёрки. Никогда не сплитуйте десятки и пятёрки.','Стойте на жёстких 12–16 против 2–6 дилера (с 12 берите против 2 и 3): дилер часто перебирает.','Берите на жёстких 12–16 против 7–A: дилер часто набирает 17 и больше.','Удваивайте 11 против всего, кроме туза, и 10 против 2–9.','Никогда не берите страховку, если не считаете карты.']),
  ('cta',),('p','Когда выучите таблицу, переходите к <a href="how-to-count-cards.html">подсчёту карт</a> и <a href="illustrious-18.html">отклонениям</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 и Fab 4: отклонения в блэкджеке по true count',d='Самые ценные отклонения от стратегии для счётчиков карт: Illustrious 18 и Fab 4 с индексами true count.',h='Illustrious 18 и Fab 4',b=[
  ('p','Счётчики карт меняют не только ставку. При определённом true count меняется и лучшее действие. <b>Illustrious 18</b> — восемнадцать самых ценных отклонений, а <b>Fab 4</b> — четыре дополнительных случая сдачи. Вместе они дают большую часть пользы от отклонений.'),
  ('dev',),
  ('h2','Как пользоваться таблицей'),('p','Найдите свою руку и карту дилера. Если true count равен индексу или выше, делайте первое действие, иначе второе. Индексы для Hi-Lo, 6 колод, дилер стоит на мягких 17.'),
  ('h2','Самые важные'),('ul',['<b>Страховка при +3:</b> самое ценное отдельное отклонение.','<b>16 против 10:</b> стоп при 0 и выше.','<b>15 против 10:</b> стоп при +4 и выше.','<b>10 против 10 и 11 против A:</b> удваивайте при высоком счёте.']),
  ('cta',),('p','Только начинаете? Начните с гайда <a href="how-to-count-cards.html">как считать карты</a>.')]),
 })

C['vi']=dict(
 name='Tiếng Việt',ui=dict(guides='Hướng dẫn',cta='Luyện tập với 21Mentor',ctasub='Miễn phí, ngay trên trình duyệt. Trường Đếm bài, bài tập và huấn luyện viên kiểm tra mọi quyết định.',open='Mở trình luyện tập',hand='Bài của bạn',up='Lá của nhà cái',hard='Bài cứng',soft='Bài mềm',pairs='Đôi',H='Rút',S='Dừng',D='Gấp đôi, nếu không thì rút',Ds='Gấp đôi, nếu không thì dừng',P='Tách',rules='Luật: 6 bộ bài, nhà cái dừng ở 17 mềm, được gấp đôi sau khi tách, không đầu hàng.',act='Nước đi',at='True count',other='Hướng dẫn khác',disc='21Mentor là ứng dụng luyện tập với điểm ảo. Đây không phải sòng bạc và không bao giờ dùng tiền thật.',ins='Bảo hiểm',sur='Đầu hàng',otherwise='nếu không thì',home='Trang chủ'),
 pages={
 'how-to-count-cards':dict(t='Cách đếm bài blackjack: Hi-Lo từng bước',d='Học đếm bài từ đầu với hệ Hi-Lo: giá trị lá bài, running count, true count và cách đặt cược. Kèm trình luyện tập miễn phí.',h='Cách đếm bài trong blackjack',b=[
  ('p','Đếm bài không phải phép thuật và bạn không cần trí nhớ siêu phàm. Bạn chỉ giữ một con số trong đầu và điều chỉnh khi bài được chia. Khi con số cao, những lá còn lại có lợi cho bạn. Hệ phổ biến nhất là <b>Hi-Lo</b>, và bài này hướng dẫn từng bước.'),
  ('h2','1. Gán giá trị cho mỗi lá'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (lá thấp)','<b>7, 8, 9</b> = 0 (trung tính)','<b>10, J, Q, K, A</b> = −1 (lá cao)']),
  ('p','Lá thấp giúp nhà cái, lá cao giúp bạn: nhiều blackjack hơn (trả 3:2), gấp đôi mạnh hơn và nhà cái quắc thường hơn. Khi lá thấp ra khỏi shoe, lá cao còn lại nhiều hơn.'),
  ('h2','2. Giữ running count'),('p','Bắt đầu từ 0 khi shoe được xáo. Cộng giá trị mọi lá bạn thấy: của bạn, của nhà cái và của người chơi khác. Tổng đó là <b>running count</b>. Một bộ bài đầy đủ cộng lại đúng bằng 0, một cách tự kiểm tra tốt.'),
  ('p','Mẹo: đếm theo cặp. Một lá cao và một lá thấp triệt tiêu nhau, bạn chỉ cần đếm phần còn lại.'),
  ('h2','3. Đổi sang true count'),('p','Running count +6 có ý nghĩa lớn khi còn một bộ và ít ý nghĩa khi còn sáu bộ. Chia running count cho số bộ còn lại và bỏ phần thập phân. Đó là <b>true count</b>. Ví dụ: running count +9 với 3 bộ còn lại cho true count +3.'),
  ('p','Số bộ còn lại được ước lượng bằng cách nhìn khay bài bỏ. Nếu trong đó có 2 trên 6 bộ, còn khoảng 4 bộ.'),
  ('h2','4. Đặt cược theo true count'),('p','Khi true count từ +1 trở xuống, đặt mức tối thiểu. Khi tăng lên, tăng cược. Thang thường dùng: +2 = 2 đơn vị, +3 = 4, +4 = 6, +5 trở lên = 8 đơn vị. Lợi thế đến từ đây.'),
  ('h2','5. Đổi cách chơi ở một số mức đếm'),('p','Một số quyết định thay đổi theo số đếm, ví dụ dừng ở 16 trước 10 khi true count từ 0 trở lên, và mua bảo hiểm từ +3. Đây là các <a href="illustrious-18.html">sai lệch</a>. Hãy học <a href="basic-strategy.html">chiến lược cơ bản</a> trước.'),
  ('h2','Cách luyện tập'),('ol',['Gọi giá trị từng lá cho đến khi thành phản xạ.','Đếm hết một bộ bài dưới 60 giây (chuyên gia làm trong khoảng 25 giây).','Đếm ở tốc độ bàn thật với nhiều người chơi.','Thêm true count, đặt cược và sai lệch.']),
  ('cta',),
  ('h2','Đếm bài có hợp pháp không?'),('p','Đếm bài trong đầu thường là hợp pháp, vì bạn chỉ dùng thông tin mà cả bàn đều thấy. Tuy nhiên sòng bạc là doanh nghiệp tư nhân và có thể yêu cầu người chơi ngừng chơi blackjack. Quy định khác nhau ở mỗi quốc gia, hãy kiểm tra quy định nơi bạn chơi.')]),
 'basic-strategy':dict(t='Bảng chiến lược cơ bản blackjack (6 bộ bài) kèm giải thích',d='Bảng chiến lược cơ bản blackjack đầy đủ cho 6 bộ bài: bài cứng, bài mềm và đôi, giải thích đơn giản, kèm trình luyện tập miễn phí.',h='Chiến lược cơ bản blackjack',b=[
  ('p','Chiến lược cơ bản là quyết định tối ưu về mặt toán học cho mọi tổ hợp giữa bài của bạn và lá ngửa của nhà cái. Nó được tính bằng mô phỏng máy tính và giảm lợi thế nhà cái xuống khoảng nửa phần trăm. Bạn cần nắm nó trước khi đếm bài có giá trị.'),
  ('chart',),
  ('h2','Cách đọc bảng'),('ul',['Tìm bài của bạn ở bên trái và lá của nhà cái ở trên cùng.','Bài <b>cứng</b> không có A, hoặc có A buộc phải tính là 1.','Bài <b>mềm</b> có A tính là 11, ví dụ A+6 = 17 mềm.','Xem <b>đôi</b> trước, rồi bài mềm, cuối cùng là bài cứng.']),
  ('h2','Những quy tắc quan trọng nhất'),('ul',['Luôn tách đôi A và đôi 8. Không bao giờ tách đôi 10 hay đôi 5.','Dừng ở 12–16 cứng trước 2–6 của nhà cái (12 rút trước 2 và 3), vì nhà cái hay quắc.','Rút ở 12–16 cứng trước 7–A, vì nhà cái thường đạt 17 trở lên.','Gấp đôi 11 trước mọi lá trừ A, và 10 trước 2–9.','Không bao giờ mua bảo hiểm nếu bạn không đếm bài.']),
  ('cta',),('p','Khi đã thuộc bảng, bước tiếp theo là <a href="how-to-count-cards.html">đếm bài</a> và <a href="illustrious-18.html">sai lệch</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 và Fab 4: sai lệch blackjack theo true count',d='Những sai lệch chiến lược giá trị nhất cho người đếm bài: Illustrious 18 và Fab 4 kèm chỉ số true count.',h='Illustrious 18 và Fab 4',b=[
  ('p','Người đếm bài không chỉ thay đổi mức cược. Ở một số true count, nước đi tốt nhất cũng thay đổi. <b>Illustrious 18</b> là mười tám sai lệch giá trị nhất, còn <b>Fab 4</b> là bốn tình huống đầu hàng bổ sung. Cùng nhau chúng mang lại phần lớn giá trị của việc đổi cách chơi.'),
  ('dev',),
  ('h2','Cách dùng bảng'),('p','Tìm bài của bạn và lá của nhà cái. Nếu true count bằng hoặc cao hơn chỉ số, chọn nước đi thứ nhất, nếu không chọn nước thứ hai. Chỉ số áp dụng cho Hi-Lo với 6 bộ bài, nhà cái dừng ở 17 mềm.'),
  ('h2','Quan trọng nhất'),('ul',['<b>Bảo hiểm ở +3:</b> sai lệch đơn lẻ giá trị nhất.','<b>16 trước 10:</b> dừng từ 0 trở lên.','<b>15 trước 10:</b> dừng từ +4 trở lên.','<b>10 trước 10 và 11 trước A:</b> gấp đôi khi số đếm cao.']),
  ('cta',),('p','Mới bắt đầu đếm bài? Hãy đọc <a href="how-to-count-cards.html">cách đếm bài</a>.')]),
 })

C['hi']=dict(
 name='हिन्दी',ui=dict(guides='गाइड',cta='21Mentor में अभ्यास करें',ctasub='मुफ़्त, सीधे ब्राउज़र में। काउंटिंग स्कूल, अभ्यास और एक कोच जो हर फ़ैसला जाँचता है।',open='ट्रेनर खोलें',hand='आपका हाथ',up='डीलर का कार्ड',hard='हार्ड हैंड',soft='सॉफ़्ट हैंड',pairs='जोड़े',H='हिट',S='स्टैंड',D='डबल, वरना हिट',Ds='डबल, वरना स्टैंड',P='स्प्लिट',rules='नियम: 6 डेक, डीलर सॉफ़्ट 17 पर रुकता है, स्प्लिट के बाद डबल की अनुमति, सरेंडर नहीं।',act='चाल',at='True count',other='और गाइड',disc='21Mentor वर्चुअल पॉइंट वाला एक ट्रेनिंग ऐप है। यह कैसीनो नहीं है और कभी असली पैसे का उपयोग नहीं करता।',ins='इंश्योरेंस',sur='सरेंडर',otherwise='वरना',home='होम'),
 pages={
 'how-to-count-cards':dict(t='ब्लैकजैक में कार्ड कैसे गिनें: Hi-Lo स्टेप बाय स्टेप',d='Hi-Lo सिस्टम से शुरुआत से कार्ड काउंटिंग सीखें: कार्ड के मान, running count, true count और दांव। मुफ़्त ट्रेनर शामिल।',h='ब्लैकजैक में कार्ड कैसे गिनें',b=[
  ('p','कार्ड काउंटिंग कोई जादू नहीं है और इसके लिए फ़ोटोग्राफ़िक मेमोरी नहीं चाहिए। आप दिमाग़ में बस एक संख्या रखते हैं और कार्ड बँटने के साथ उसे बदलते हैं। जब संख्या ऊँची हो, बचे हुए कार्ड आपके पक्ष में होते हैं। सबसे लोकप्रिय सिस्टम <b>Hi-Lo</b> है, और यह गाइड उसे क़दम-दर-क़दम समझाती है।'),
  ('h2','1. हर कार्ड को एक मान दें'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (छोटे कार्ड)','<b>7, 8, 9</b> = 0 (न्यूट्रल)','<b>10, J, Q, K, A</b> = −1 (बड़े कार्ड)']),
  ('p','छोटे कार्ड डीलर की मदद करते हैं, बड़े कार्ड आपकी: ज़्यादा ब्लैकजैक (3:2 भुगतान), मज़बूत डबल और डीलर ज़्यादा बार बस्ट होता है। जब छोटे कार्ड शू से निकल जाते हैं, तो बड़े कार्ड ज़्यादा बचते हैं।'),
  ('h2','2. running count रखें'),('p','शू फेंटे जाने पर 0 से शुरू करें। हर दिखे कार्ड का मान जोड़ें: आपके, डीलर के और बाक़ी खिलाड़ियों के। यह कुल <b>running count</b> है। पूरा डेक ठीक 0 बनता है, जो अच्छी जाँच है।'),
  ('p','टिप: जोड़ों में गिनें। एक बड़ा और एक छोटा कार्ड एक-दूसरे को काट देते हैं, सिर्फ़ बचा हुआ गिनें।'),
  ('h2','3. true count में बदलें'),('p','+6 का running count एक डेक बचने पर बहुत मायने रखता है और छह डेक बचने पर कम। running count को बचे डेक की संख्या से भाग दें और दशमलव हटा दें। यही <b>true count</b> है। उदाहरण: 3 डेक बचे हों और running count +9 हो तो true count +3 होगा।'),
  ('p','बचे डेक का अंदाज़ा डिस्कार्ड ट्रे देखकर लगाएँ। अगर उसमें 6 में से 2 डेक हैं, तो लगभग 4 बचे हैं।'),
  ('h2','4. true count के हिसाब से दांव लगाएँ'),('p','true count +1 या कम पर न्यूनतम दांव लगाएँ। गिनती बढ़ने पर दांव बढ़ाएँ। एक आम सीढ़ी: +2 = 2 यूनिट, +3 = 4, +4 = 6, +5 या ज़्यादा = 8 यूनिट। बढ़त यहीं से आती है।'),
  ('h2','5. कुछ गिनती पर खेल बदलें'),('p','कुछ फ़ैसले गिनती के साथ बदलते हैं, जैसे true count 0 या ज़्यादा पर 10 के ख़िलाफ़ 16 पर स्टैंड करना और +3 या ज़्यादा पर इंश्योरेंस लेना। इन्हें <a href="illustrious-18.html">डेविएशन</a> कहते हैं। पहले <a href="basic-strategy.html">बेसिक स्ट्रैटेजी</a> सीखें।'),
  ('h2','अभ्यास कैसे करें'),('ol',['एक-एक कार्ड का मान तब तक बोलें जब तक यह अपने-आप न होने लगे।','पूरा डेक 60 सेकंड से कम में गिनें (विशेषज्ञ लगभग 25 सेकंड लेते हैं)।','कई खिलाड़ियों के साथ असली टेबल की रफ़्तार से गिनें।','true count, दांव और डेविएशन जोड़ें।']),
  ('cta',),
  ('h2','क्या कार्ड गिनना क़ानूनी है?'),('p','मन में कार्ड गिनना आम तौर पर क़ानूनी है, क्योंकि आप सिर्फ़ वही जानकारी इस्तेमाल करते हैं जो टेबल पर सबको दिखती है। लेकिन कैसीनो निजी कारोबार हैं और किसी खिलाड़ी से ब्लैकजैक खेलना बंद करने को कह सकते हैं। नियम देश के हिसाब से बदलते हैं, इसलिए जहाँ आप खेलते हैं वहाँ के नियम जाँचें।')]),
 'basic-strategy':dict(t='ब्लैकजैक बेसिक स्ट्रैटेजी चार्ट (6 डेक) और व्याख्या',d='6 डेक के लिए पूरा ब्लैकजैक बेसिक स्ट्रैटेजी चार्ट: हार्ड हैंड, सॉफ़्ट हैंड और जोड़े, आसान व्याख्या और मुफ़्त ट्रेनर के साथ।',h='ब्लैकजैक बेसिक स्ट्रैटेजी',b=[
  ('p','बेसिक स्ट्रैटेजी आपके हाथ और डीलर के खुले कार्ड के हर मेल के लिए गणित के हिसाब से सबसे अच्छा फ़ैसला है। इसे कंप्यूटर सिमुलेशन से निकाला गया है और यह हाउस एज को लगभग आधा प्रतिशत तक घटा देती है। कार्ड काउंटिंग से फ़ायदा उठाने से पहले यह ज़रूरी है।'),
  ('chart',),
  ('h2','चार्ट कैसे पढ़ें'),('ul',['अपना हाथ बाईं ओर और डीलर का कार्ड ऊपर ढूँढें।','<b>हार्ड</b> हैंड में इक्का नहीं होता, या इक्का 1 गिनना ज़रूरी होता है।','<b>सॉफ़्ट</b> हैंड में इक्का 11 गिना जाता है, जैसे A+6 = सॉफ़्ट 17।','पहले <b>जोड़े</b> देखें, फिर सॉफ़्ट, फिर हार्ड।']),
  ('h2','सबसे ज़रूरी नियम'),('ul',['इक्के और आठ हमेशा स्प्लिट करें। दस और पाँच कभी स्प्लिट न करें।','डीलर के 2–6 के ख़िलाफ़ हार्ड 12–16 पर स्टैंड करें (12 पर 2 और 3 के ख़िलाफ़ हिट), क्योंकि डीलर अक्सर बस्ट होता है।','7–A के ख़िलाफ़ हार्ड 12–16 पर हिट करें, क्योंकि डीलर अक्सर 17 या ज़्यादा बना लेता है।','11 को इक्के के अलावा हर कार्ड के ख़िलाफ़ और 10 को 2–9 के ख़िलाफ़ डबल करें।','अगर आप कार्ड नहीं गिनते तो कभी इंश्योरेंस न लें।']),
  ('cta',),('p','चार्ट याद होने के बाद अगला क़दम है <a href="how-to-count-cards.html">कार्ड काउंटिंग</a> और <a href="illustrious-18.html">डेविएशन</a>।')]),
 'illustrious-18':dict(t='Illustrious 18 और Fab 4: true count के हिसाब से ब्लैकजैक डेविएशन',d='कार्ड गिनने वालों के लिए सबसे क़ीमती स्ट्रैटेजी डेविएशन: true count इंडेक्स के साथ Illustrious 18 और Fab 4।',h='Illustrious 18 और Fab 4',b=[
  ('p','कार्ड गिनने वाले सिर्फ़ दांव नहीं बदलते। कुछ true count पर सबसे अच्छी चाल भी बदल जाती है। <b>Illustrious 18</b> सबसे क़ीमती अठारह डेविएशन हैं, और <b>Fab 4</b> चार अतिरिक्त सरेंडर हैं। मिलकर ये डेविएशन का ज़्यादातर फ़ायदा देते हैं।'),
  ('dev',),
  ('h2','टेबल कैसे इस्तेमाल करें'),('p','अपना हाथ और डीलर का कार्ड ढूँढें। अगर true count इंडेक्स के बराबर या ज़्यादा है तो पहली चाल चलें, वरना दूसरी। इंडेक्स 6 डेक वाले Hi-Lo के लिए हैं जहाँ डीलर सॉफ़्ट 17 पर रुकता है।'),
  ('h2','सबसे ज़रूरी'),('ul',['<b>+3 पर इंश्योरेंस:</b> अकेला सबसे क़ीमती डेविएशन।','<b>10 के ख़िलाफ़ 16:</b> 0 या ज़्यादा पर स्टैंड।','<b>10 के ख़िलाफ़ 15:</b> +4 या ज़्यादा पर स्टैंड।','<b>10 के ख़िलाफ़ 10 और A के ख़िलाफ़ 11:</b> ऊँची गिनती पर डबल।']),
  ('cta',),('p','काउंटिंग में नए हैं? <a href="how-to-count-cards.html">कार्ड कैसे गिनें</a> से शुरू करें।')]),
 })

C['ja']=dict(
 name='日本語',ui=dict(guides='ガイド',cta='21Mentorで練習',ctasub='無料・ブラウザですぐ使えます。カウンティングスクール、練習問題、すべての判断をチェックするコーチ付き。',open='トレーナーを開く',hand='あなたの手',up='ディーラーのアップカード',hard='ハードハンド',soft='ソフトハンド',pairs='ペア',H='ヒット',S='スタンド',D='ダブル（不可ならヒット）',Ds='ダブル（不可ならスタンド）',P='スプリット',rules='ルール：6デッキ、ディーラーはソフト17でスタンド、スプリット後のダブル可、サレンダーなし。',act='アクション',at='True count',other='ほかのガイド',disc='21Mentorは仮想ポイントで練習するトレーニングアプリです。カジノではなく、実際のお金は一切使いません。',ins='インシュランス',sur='サレンダー',otherwise='それ以外は',home='ホーム'),
 pages={
 'how-to-count-cards':dict(t='ブラックジャックのカードカウンティング入門：Hi-Loをステップごとに解説',d='Hi-Loシステムでカードカウンティングを基礎から学ぶ：カードの値、ランニングカウント、トゥルーカウント、ベット。無料トレーナー付き。',h='ブラックジャックのカードカウンティング',b=[
  ('p','カードカウンティングは魔法ではなく、写真のような記憶力も要りません。頭の中に数字をひとつだけ持ち、カードが配られるたびに更新します。数字が高いとき、残りのカードはあなたに有利です。最も人気のある方式は<b>Hi-Lo</b>で、このガイドではそれを一歩ずつ説明します。'),
  ('h2','1. カードに値をつける'),('ul',['<b>2, 3, 4, 5, 6</b> = +1（ローカード）','<b>7, 8, 9</b> = 0（ニュートラル）','<b>10, J, Q, K, A</b> = −1（ハイカード）']),
  ('p','ローカードはディーラーに、ハイカードはあなたに有利です。ブラックジャック（3:2配当）が増え、ダブルが強くなり、ディーラーのバーストも増えます。ローカードがシューから出ていくほど、ハイカードの割合が高くなります。'),
  ('h2','2. ランニングカウントを数える'),('p','シューがシャッフルされたら0から始めます。見えたカードすべての値を足します。自分、ディーラー、ほかのプレイヤーのカードです。この合計が<b>ランニングカウント</b>です。1デッキ全部を数えるとちょうど0になるので、良いセルフチェックになります。'),
  ('p','コツ：2枚ずつ数えましょう。ハイカードとローカードは打ち消し合うので、残りだけ数えれば済みます。'),
  ('h2','3. トゥルーカウントに換算する'),('p','ランニングカウント+6は、残り1デッキなら大きく、残り6デッキなら小さな意味しかありません。ランニングカウントを残りデッキ数で割り、小数点以下を切り捨てます。これが<b>トゥルーカウント</b>です。例：残り3デッキでランニングカウント+9なら、トゥルーカウントは+3です。'),
  ('p','残りデッキ数はディスカードトレイを見て見積もります。6デッキ中2デッキ分があれば、残りは約4デッキです。'),
  ('h2','4. トゥルーカウントでベットする'),('p','トゥルーカウントが+1以下なら最小ベット。上がるにつれてベットを増やします。よくある例：+2 = 2ユニット、+3 = 4、+4 = 6、+5以上 = 8ユニット。優位性はここから生まれます。'),
  ('h2','5. 特定のカウントでプレイを変える'),('p','一部の判断はカウントで変わります。たとえばトゥルーカウント0以上なら16対10でスタンド、+3以上ならインシュランスを取ります。これを<a href="illustrious-18.html">ディビエーション</a>と呼びます。まずは<a href="basic-strategy.html">ベーシックストラテジー</a>を覚えましょう。'),
  ('h2','練習の手順'),('ol',['1枚ずつカードの値を言い、自然にできるまで繰り返す。','1デッキを60秒以内で数え切る（上級者は約25秒）。','複数プレイヤーがいる実際のテーブルの速さで数える。','トゥルーカウント、ベット、ディビエーションを加える。']),
  ('cta',),
  ('h2','カードカウンティングは合法？'),('p','頭の中でカードを数えることは、テーブルの全員が見ている情報しか使わないため、一般的には合法です。ただしカジノは私企業なので、プレイヤーにブラックジャックをやめるよう求めることがあります。規則は国によって異なるため、プレイする場所のルールを確認してください。')]),
 'basic-strategy':dict(t='ブラックジャック ベーシックストラテジー表（6デッキ）と解説',d='6デッキ用のブラックジャック・ベーシックストラテジー完全表：ハードハンド、ソフトハンド、ペアをわかりやすく解説。無料トレーナー付き。',h='ブラックジャックのベーシックストラテジー',b=[
  ('p','ベーシックストラテジーとは、あなたの手とディーラーのアップカードのあらゆる組み合わせに対する、数学的に最善の判断です。コンピュータシミュレーションで導かれ、ハウスエッジを約0.5%まで下げます。カードカウンティングを活かすには、まずこれが必要です。'),
  ('chart',),
  ('h2','表の読み方'),('ul',['左で自分の手、上でディーラーのカードを探します。','<b>ハード</b>ハンドはAがないか、Aを1として数えるしかない手です。','<b>ソフト</b>ハンドはAを11として数える手です。例：A+6 = ソフト17。','まず<b>ペア</b>、次にソフト、最後にハードを確認します。']),
  ('h2','最も大切なルール'),('ul',['AとAのペア、8のペアは必ずスプリット。10と5のペアは絶対にスプリットしない。','ディーラーの2〜6に対してハード12〜16はスタンド（12は2と3にヒット）。ディーラーがバーストしやすいからです。','7〜Aに対してハード12〜16はヒット。ディーラーは17以上になりやすいからです。','11はA以外すべてにダブル、10は2〜9にダブル。','カウントしていないならインシュランスは絶対に取らない。']),
  ('cta',),('p','表を覚えたら、次は<a href="how-to-count-cards.html">カードカウンティング</a>と<a href="illustrious-18.html">ディビエーション</a>です。')]),
 'illustrious-18':dict(t='Illustrious 18とFab 4：トゥルーカウント別ブラックジャックのディビエーション',d='カウンターにとって最も価値のある戦略ディビエーション：トゥルーカウント指数つきのIllustrious 18とFab 4。',h='Illustrious 18とFab 4',b=[
  ('p','カウンターが変えるのはベットだけではありません。特定のトゥルーカウントでは最善のプレイも変わります。<b>Illustrious 18</b>は最も価値の高い18のディビエーション、<b>Fab 4</b>は4つの追加のサレンダーです。これらでディビエーションの価値の大部分が得られます。'),
  ('dev',),
  ('h2','表の使い方'),('p','自分の手とディーラーのカードを探します。トゥルーカウントが指数以上なら最初のアクション、そうでなければ2番目のアクションを選びます。指数はHi-Lo、6デッキ、ディーラーがソフト17でスタンドする場合のものです。'),
  ('h2','特に重要なもの'),('ul',['<b>+3でインシュランス：</b>単独で最も価値の高いディビエーション。','<b>16対10：</b>0以上でスタンド。','<b>15対10：</b>+4以上でスタンド。','<b>10対10と11対A：</b>カウントが高いときにダブル。']),
  ('cta',),('p','カウンティングは初めてですか？<a href="how-to-count-cards.html">カードカウンティング入門</a>から始めましょう。')]),
 })

C['ko']=dict(
 name='한국어',ui=dict(guides='가이드',cta='21Mentor로 연습하기',ctasub='무료, 브라우저에서 바로. 카운팅 스쿨, 연습 문제, 모든 결정을 확인하는 코치.',open='트레이너 열기',hand='내 핸드',up='딜러 업카드',hard='하드 핸드',soft='소프트 핸드',pairs='페어',H='히트',S='스탠드',D='더블, 안 되면 히트',Ds='더블, 안 되면 스탠드',P='스플릿',rules='규칙: 6덱, 딜러는 소프트 17에서 스탠드, 스플릿 후 더블 허용, 서렌더 없음.',act='액션',at='True count',other='다른 가이드',disc='21Mentor는 가상 포인트로 연습하는 트레이닝 앱입니다. 카지노가 아니며 실제 돈을 절대 사용하지 않습니다.',ins='인슈어런스',sur='서렌더',otherwise='아니면',home='홈'),
 pages={
 'how-to-count-cards':dict(t='블랙잭 카드 카운팅 방법: Hi-Lo 단계별 가이드',d='Hi-Lo 시스템으로 카드 카운팅을 처음부터 배우세요: 카드 값, running count, true count, 베팅. 무료 트레이너 포함.',h='블랙잭 카드 카운팅 방법',b=[
  ('p','카드 카운팅은 마법이 아니며 사진 같은 기억력도 필요 없습니다. 머릿속에 숫자 하나를 두고 카드가 나올 때마다 바꾸면 됩니다. 숫자가 높을 때 남은 카드가 당신에게 유리합니다. 가장 인기 있는 시스템은 <b>Hi-Lo</b>이며, 이 가이드에서 단계별로 설명합니다.'),
  ('h2','1. 카드마다 값을 정하기'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (낮은 카드)','<b>7, 8, 9</b> = 0 (중립)','<b>10, J, Q, K, A</b> = −1 (높은 카드)']),
  ('p','낮은 카드는 딜러에게, 높은 카드는 당신에게 유리합니다. 블랙잭(3:2 지급)이 늘고, 더블이 강해지며, 딜러가 더 자주 버스트합니다. 낮은 카드가 슈에서 빠져나가면 높은 카드 비율이 올라갑니다.'),
  ('h2','2. running count 세기'),('p','슈를 섞으면 0에서 시작합니다. 보이는 모든 카드의 값을 더합니다: 내 카드, 딜러 카드, 다른 플레이어 카드. 이 합계가 <b>running count</b>입니다. 한 덱 전체를 세면 정확히 0이 되므로 좋은 자가 점검이 됩니다.'),
  ('p','팁: 두 장씩 세세요. 높은 카드와 낮은 카드는 서로 상쇄되므로 남은 것만 세면 됩니다.'),
  ('h2','3. true count로 바꾸기'),('p','running count +6은 한 덱이 남았을 때는 크고 여섯 덱이 남았을 때는 작은 의미입니다. running count를 남은 덱 수로 나누고 소수점은 버립니다. 이것이 <b>true count</b>입니다. 예: 3덱이 남았고 running count가 +9이면 true count는 +3입니다.'),
  ('p','남은 덱 수는 디스카드 트레이를 보고 추정합니다. 6덱 중 2덱이 쌓여 있으면 약 4덱이 남은 것입니다.'),
  ('h2','4. true count에 따라 베팅하기'),('p','true count +1 이하에서는 최소 금액을 겁니다. 올라가면 베팅을 늘립니다. 흔한 단계: +2 = 2유닛, +3 = 4, +4 = 6, +5 이상 = 8유닛. 우위는 여기서 나옵니다.'),
  ('h2','5. 특정 카운트에서 플레이 바꾸기'),('p','일부 결정은 카운트에 따라 바뀝니다. 예를 들어 true count 0 이상이면 10 상대 16에서 스탠드, +3 이상이면 인슈어런스를 받습니다. 이를 <a href="illustrious-18.html">편차(디비에이션)</a>라고 합니다. 먼저 <a href="basic-strategy.html">기본 전략</a>을 익히세요.'),
  ('h2','연습 방법'),('ol',['카드 한 장씩 값을 말하며 자동으로 나올 때까지 연습합니다.','한 덱 전체를 60초 안에 셉니다 (숙련자는 약 25초).','여러 플레이어가 있는 실제 테이블 속도로 셉니다.','true count, 베팅, 편차를 더합니다.']),
  ('cta',),
  ('h2','카드 카운팅은 합법인가요?'),('p','머릿속으로 카드를 세는 것은 테이블의 모두가 보는 정보만 사용하므로 일반적으로 합법입니다. 다만 카지노는 사기업이라 플레이어에게 블랙잭을 그만두라고 요청할 수 있습니다. 규정은 나라마다 다르니 플레이하는 곳의 규정을 확인하세요.')]),
 'basic-strategy':dict(t='블랙잭 기본 전략표 (6덱)와 설명',d='6덱용 블랙잭 기본 전략 전체 표: 하드 핸드, 소프트 핸드, 페어를 쉽게 설명하고 무료 트레이너를 제공합니다.',h='블랙잭 기본 전략',b=[
  ('p','기본 전략은 내 핸드와 딜러 업카드의 모든 조합에 대해 수학적으로 가장 좋은 결정입니다. 컴퓨터 시뮬레이션으로 계산되었으며 하우스 엣지를 약 0.5%까지 낮춥니다. 카드 카운팅이 의미 있으려면 먼저 이것이 필요합니다.'),
  ('chart',),
  ('h2','표 읽는 법'),('ul',['왼쪽에서 내 핸드를, 위쪽에서 딜러 카드를 찾습니다.','<b>하드</b> 핸드는 에이스가 없거나 에이스를 1로 세야 하는 핸드입니다.','<b>소프트</b> 핸드는 에이스를 11로 세는 핸드입니다. 예: A+6 = 소프트 17.','<b>페어</b>를 먼저, 그다음 소프트, 마지막으로 하드를 확인합니다.']),
  ('h2','가장 중요한 규칙'),('ul',['에이스와 8 페어는 항상 스플릿. 10과 5 페어는 절대 스플릿하지 않습니다.','딜러 2–6 상대로 하드 12–16은 스탠드 (12는 2와 3 상대로 히트). 딜러가 자주 버스트하기 때문입니다.','7–A 상대로 하드 12–16은 히트. 딜러가 17 이상을 자주 만들기 때문입니다.','11은 에이스를 제외한 모든 카드에, 10은 2–9에 더블.','카드를 세지 않는다면 인슈어런스는 절대 받지 마세요.']),
  ('cta',),('p','표를 익혔다면 다음은 <a href="how-to-count-cards.html">카드 카운팅</a>과 <a href="illustrious-18.html">편차</a>입니다.')]),
 'illustrious-18':dict(t='Illustrious 18과 Fab 4: true count별 블랙잭 편차',d='카드 카운터에게 가장 가치 있는 전략 편차: true count 지수와 함께 보는 Illustrious 18과 Fab 4.',h='Illustrious 18과 Fab 4',b=[
  ('p','카운터는 베팅만 바꾸지 않습니다. 특정 true count에서는 최선의 플레이도 바뀝니다. <b>Illustrious 18</b>은 가장 가치 있는 18개의 편차이고, <b>Fab 4</b>는 4개의 추가 서렌더입니다. 둘을 합치면 편차로 얻을 수 있는 가치의 대부분을 얻습니다.'),
  ('dev',),
  ('h2','표 사용법'),('p','내 핸드와 딜러 카드를 찾습니다. true count가 지수 이상이면 첫 번째 액션을, 아니면 두 번째 액션을 합니다. 지수는 6덱 Hi-Lo, 딜러가 소프트 17에서 스탠드하는 경우 기준입니다.'),
  ('h2','가장 중요한 것'),('ul',['<b>+3에서 인슈어런스:</b> 단일 편차 중 가장 가치가 큽니다.','<b>10 상대 16:</b> 0 이상이면 스탠드.','<b>10 상대 15:</b> +4 이상이면 스탠드.','<b>10 상대 10, A 상대 11:</b> 카운트가 높을 때 더블.']),
  ('cta',),('p','카운팅이 처음이라면 <a href="how-to-count-cards.html">카드 카운팅 방법</a>부터 시작하세요.')]),
 })

C['zh']=dict(
 name='简体中文',ui=dict(guides='攻略',cta='在 21Mentor 练习',ctasub='免费，直接在浏览器中使用。算牌学校、练习题，以及检查每个决定的教练。',open='打开训练器',hand='你的手牌',up='庄家明牌',hard='硬牌',soft='软牌',pairs='对子',H='要牌',S='停牌',D='加倍，否则要牌',Ds='加倍，否则停牌',P='分牌',rules='规则：6 副牌，庄家软 17 停牌，分牌后可加倍，不可投降。',act='操作',at='True count',other='更多攻略',disc='21Mentor 是使用虚拟积分的训练应用。它不是赌场，也从不使用真钱。',ins='保险',sur='投降',otherwise='否则',home='首页'),
 pages={
 'how-to-count-cards':dict(t='21点怎么算牌：Hi-Lo 算牌法分步教学',d='用 Hi-Lo 系统从零学会算牌：牌值、running count、true count 和下注。附免费训练器。',h='21点怎么算牌',b=[
  ('p','算牌不是魔术，也不需要过目不忘。你只需在脑中记一个数字，并随着发牌不断调整。数字高时，剩下的牌对你有利。最流行的系统是 <b>Hi-Lo</b>，本攻略一步步带你学会。'),
  ('h2','1. 给每张牌一个值'),('ul',['<b>2、3、4、5、6</b> = +1（小牌）','<b>7、8、9</b> = 0（中性）','<b>10、J、Q、K、A</b> = −1（大牌）']),
  ('p','小牌帮助庄家，大牌帮助你：更多 21 点（赔 3:2）、更强的加倍，庄家也更常爆牌。小牌离开牌靴后，剩下的大牌比例就更高。'),
  ('h2','2. 记 running count'),('p','牌靴洗牌后从 0 开始。把看到的每张牌的值加起来：你的、庄家的和其他玩家的。这个总数就是 <b>running count</b>。一整副牌加起来正好是 0，是很好的自测方法。'),
  ('p','技巧：两张一起算。一大一小相互抵消，只需算剩下的。'),
  ('h2','3. 换算成 true count'),('p','running count +6 在只剩一副牌时意义很大，剩六副时意义很小。用 running count 除以剩余副数并舍去小数，就是 <b>true count</b>。例：剩 3 副牌、running count +9，true count 为 +3。'),
  ('p','剩余副数可以看弃牌架来估计。如果里面有 6 副中的 2 副，大约还剩 4 副。'),
  ('h2','4. 按 true count 下注'),('p','true count 为 +1 或更低时下最低注。计数升高就加注。常见梯度：+2 = 2 个单位，+3 = 4，+4 = 6，+5 及以上 = 8 个单位。优势就来自这里。'),
  ('h2','5. 在特定计数下改变打法'),('p','有些决定会随计数改变，例如 true count 0 或以上时 16 对 10 停牌，+3 或以上时买保险。这些叫做<a href="illustrious-18.html">偏离策略</a>。请先学会<a href="basic-strategy.html">基本策略</a>。'),
  ('h2','怎么练习'),('ol',['逐张说出牌值，直到形成条件反射。','60 秒内数完一整副牌（高手约 25 秒）。','按多名玩家的真实牌桌速度计数。','加入 true count、下注和偏离策略。']),
  ('cta',),
  ('h2','算牌合法吗？'),('p','在脑中算牌通常是合法的，因为你只用到桌上每个人都能看到的信息。但赌场是私营企业，可以要求玩家停止玩 21 点。各国规定不同，请查看你所在地的规则。')]),
 'basic-strategy':dict(t='21点基本策略表（6 副牌）及讲解',d='完整的 21 点 6 副牌基本策略表：硬牌、软牌和对子，讲解简单易懂，附免费训练器。',h='21点基本策略',b=[
  ('p','基本策略是针对你的手牌与庄家明牌每种组合的数学最优决定。它由计算机模拟得出，可把庄家优势降到约 0.5%。想让算牌有意义，先要掌握它。'),
  ('chart',),
  ('h2','怎么看这张表'),('ul',['在左侧找到你的手牌，在顶部找到庄家的牌。','<b>硬牌</b>没有 A，或 A 只能算 1。','<b>软牌</b>中有一张算作 11 的 A，例如 A+6 = 软 17。','先看<b>对子</b>，再看软牌，最后看硬牌。']),
  ('h2','最重要的规则'),('ul',['A 对和 8 对永远分牌。10 对和 5 对永远不分。','硬 12–16 对庄家 2–6 停牌（12 对 2 和 3 要牌），因为庄家常爆牌。','硬 12–16 对 7–A 要牌，因为庄家常能到 17 或以上。','11 对除 A 以外的所有牌加倍，10 对 2–9 加倍。','不算牌时永远不要买保险。']),
  ('cta',),('p','熟记这张表后，下一步是<a href="how-to-count-cards.html">算牌</a>和<a href="illustrious-18.html">偏离策略</a>。')]),
 'illustrious-18':dict(t='Illustrious 18 与 Fab 4：按 true count 的 21 点偏离策略',d='对算牌者最有价值的策略偏离：附 true count 指数的 Illustrious 18 与 Fab 4。',h='Illustrious 18 与 Fab 4',b=[
  ('p','算牌者不只改变下注。在特定 true count 下，最佳打法也会改变。<b>Illustrious 18</b> 是最有价值的十八个偏离，<b>Fab 4</b> 是四个额外的投降情形。两者合计提供了偏离策略的大部分价值。'),
  ('dev',),
  ('h2','怎么用这张表'),('p','找到你的手牌和庄家的牌。如果 true count 等于或高于指数，就做第一个操作，否则做第二个。指数适用于 6 副牌 Hi-Lo、庄家软 17 停牌。'),
  ('h2','最重要的几条'),('ul',['<b>+3 买保险：</b>单项价值最高的偏离。','<b>16 对 10：</b>0 或以上停牌。','<b>15 对 10：</b>+4 或以上停牌。','<b>10 对 10、11 对 A：</b>计数高时加倍。']),
  ('cta',),('p','刚开始学算牌？从<a href="how-to-count-cards.html">21点怎么算牌</a>开始。')]),
 })

C['zh-tw']=dict(
 name='繁體中文',ui=dict(guides='攻略',cta='在 21Mentor 練習',ctasub='免費，直接在瀏覽器中使用。算牌學校、練習題，以及檢查每個決定的教練。',open='開啟訓練器',hand='你的手牌',up='莊家明牌',hard='硬牌',soft='軟牌',pairs='對子',H='要牌',S='停牌',D='加倍，否則要牌',Ds='加倍，否則停牌',P='分牌',rules='規則：6 副牌，莊家軟 17 停牌，分牌後可加倍，不可投降。',act='動作',at='True count',other='更多攻略',disc='21Mentor 是使用虛擬點數的訓練應用程式。它不是賭場，也從不使用真錢。',ins='保險',sur='投降',otherwise='否則',home='首頁'),
 pages={
 'how-to-count-cards':dict(t='21點怎麼算牌：Hi-Lo 算牌法逐步教學',d='用 Hi-Lo 系統從零學會算牌：牌值、running count、true count 與下注。附免費訓練器。',h='21點怎麼算牌',b=[
  ('p','算牌不是魔術，也不需要過目不忘。你只需在腦中記一個數字，並隨著發牌不斷調整。數字高時，剩下的牌對你有利。最流行的系統是 <b>Hi-Lo</b>，本攻略一步步帶你學會。'),
  ('h2','1. 給每張牌一個值'),('ul',['<b>2、3、4、5、6</b> = +1（小牌）','<b>7、8、9</b> = 0（中性）','<b>10、J、Q、K、A</b> = −1（大牌）']),
  ('p','小牌幫助莊家，大牌幫助你：更多 21 點（賠 3:2）、更強的加倍，莊家也更常爆牌。小牌離開牌靴後，剩下的大牌比例就更高。'),
  ('h2','2. 記 running count'),('p','牌靴洗牌後從 0 開始。把看到的每張牌的值加起來：你的、莊家的和其他玩家的。這個總數就是 <b>running count</b>。一整副牌加起來正好是 0，是很好的自我檢測。'),
  ('p','技巧：兩張一起算。一大一小互相抵銷，只需算剩下的。'),
  ('h2','3. 換算成 true count'),('p','running count +6 在只剩一副牌時意義很大，剩六副時意義很小。用 running count 除以剩餘副數並捨去小數，就是 <b>true count</b>。例：剩 3 副牌、running count +9，true count 為 +3。'),
  ('p','剩餘副數可以看棄牌架來估計。如果裡面有 6 副中的 2 副，大約還剩 4 副。'),
  ('h2','4. 依 true count 下注'),('p','true count 為 +1 或更低時下最低注。計數升高就加注。常見梯度：+2 = 2 個單位，+3 = 4，+4 = 6，+5 以上 = 8 個單位。優勢就來自這裡。'),
  ('h2','5. 在特定計數下改變打法'),('p','有些決定會隨計數改變，例如 true count 0 以上時 16 對 10 停牌，+3 以上時買保險。這些稱為<a href="illustrious-18.html">偏離策略</a>。請先學會<a href="basic-strategy.html">基本策略</a>。'),
  ('h2','怎麼練習'),('ol',['逐張說出牌值，直到形成反射。','60 秒內數完一整副牌（高手約 25 秒）。','以多名玩家的真實牌桌速度計數。','加入 true count、下注與偏離策略。']),
  ('cta',),
  ('h2','算牌合法嗎？'),('p','在腦中算牌通常是合法的，因為你只用到桌上每個人都看得到的資訊。但賭場是私人企業，可以要求玩家停止玩 21 點。各國規定不同，請查看你所在地的規則。')]),
 'basic-strategy':dict(t='21點基本策略表（6 副牌）與說明',d='完整的 21 點 6 副牌基本策略表：硬牌、軟牌與對子，說明簡單易懂，附免費訓練器。',h='21點基本策略',b=[
  ('p','基本策略是針對你的手牌與莊家明牌每種組合的數學最佳決定。它由電腦模擬得出，可把莊家優勢降到約 0.5%。想讓算牌有意義，必須先掌握它。'),
  ('chart',),
  ('h2','怎麼看這張表'),('ul',['在左側找到你的手牌，在頂端找到莊家的牌。','<b>硬牌</b>沒有 A，或 A 只能算 1。','<b>軟牌</b>中有一張算作 11 的 A，例如 A+6 = 軟 17。','先看<b>對子</b>，再看軟牌，最後看硬牌。']),
  ('h2','最重要的規則'),('ul',['A 對和 8 對永遠分牌。10 對和 5 對永遠不分。','硬 12–16 對莊家 2–6 停牌（12 對 2 和 3 要牌），因為莊家常爆牌。','硬 12–16 對 7–A 要牌，因為莊家常能到 17 以上。','11 對 A 以外的所有牌加倍，10 對 2–9 加倍。','不算牌時永遠不要買保險。']),
  ('cta',),('p','熟記這張表後，下一步是<a href="how-to-count-cards.html">算牌</a>和<a href="illustrious-18.html">偏離策略</a>。')]),
 'illustrious-18':dict(t='Illustrious 18 與 Fab 4：依 true count 的 21 點偏離策略',d='對算牌者最有價值的策略偏離：附 true count 指數的 Illustrious 18 與 Fab 4。',h='Illustrious 18 與 Fab 4',b=[
  ('p','算牌者不只改變下注。在特定 true count 下，最佳打法也會改變。<b>Illustrious 18</b> 是最有價值的十八個偏離，<b>Fab 4</b> 是四個額外的投降情形。兩者合計提供了偏離策略的大部分價值。'),
  ('dev',),
  ('h2','怎麼使用這張表'),('p','找到你的手牌和莊家的牌。如果 true count 等於或高於指數，就做第一個動作，否則做第二個。指數適用於 6 副牌 Hi-Lo、莊家軟 17 停牌。'),
  ('h2','最重要的幾條'),('ul',['<b>+3 買保險：</b>單項價值最高的偏離。','<b>16 對 10：</b>0 以上停牌。','<b>15 對 10：</b>+4 以上停牌。','<b>10 對 10、11 對 A：</b>計數高時加倍。']),
  ('cta',),('p','剛開始學算牌？從<a href="how-to-count-cards.html">21點怎麼算牌</a>開始。')]),
 })

C['ar']=dict(
 name='العربية',dir='rtl',ui=dict(guides='أدلة',cta='تدرّب في 21Mentor',ctasub='مجانًا ومباشرة في المتصفح. مدرسة العدّ وتمارين ومدرّب يراجع كل قرار.',open='افتح المدرّب',hand='يدك',up='ورقة الموزّع',hard='الأيدي الصلبة',soft='الأيدي الليّنة',pairs='الأزواج',H='سحب',S='وقوف',D='مضاعفة، وإلا سحب',Ds='مضاعفة، وإلا وقوف',P='تقسيم',rules='القواعد: 6 مجموعات أوراق، الموزّع يقف على 17 ليّنة، المضاعفة بعد التقسيم مسموحة، بلا استسلام.',act='الحركة',at='True count',other='أدلة أخرى',disc='‏21Mentor تطبيق تدريب بنقاط افتراضية. ليس كازينو ولا يستخدم أموالًا حقيقية أبدًا.',ins='التأمين',sur='استسلام',otherwise='وإلا',home='الرئيسية',fmt='<b>{a}</b>، وإلا {b}'),
 pages={
 'how-to-count-cards':dict(t='كيف تعدّ الأوراق في البلاك جاك: نظام Hi-Lo خطوة بخطوة',d='تعلّم عدّ الأوراق من الصفر بنظام Hi-Lo: قيم الأوراق وrunning count وtrue count والرهانات. مع مدرّب مجاني.',h='كيف تعدّ الأوراق في البلاك جاك',b=[
  ('p','عدّ الأوراق ليس سحرًا ولا يحتاج إلى ذاكرة فوتوغرافية. تحتفظ برقم واحد في ذهنك وتعدّله مع توزيع الأوراق. عندما يكون الرقم مرتفعًا تكون الأوراق المتبقية في صالحك. النظام الأشهر هو <b>Hi-Lo</b>، وهذا الدليل يشرحه خطوة بخطوة.'),
  ('h2','1. أعطِ كل ورقة قيمة'),('ul',['<b>2، 3، 4، 5، 6</b> = ‎+1 (أوراق منخفضة)','<b>7، 8، 9</b> = 0 (محايدة)','<b>10، J، Q، K، A</b> = ‎−1 (أوراق مرتفعة)']),
  ('p','الأوراق المنخفضة تساعد الموزّع والمرتفعة تساعدك: بلاك جاك أكثر (يُدفع 3:2)، ومضاعفات أقوى، ويتجاوز الموزّع 21 أكثر. عندما تخرج الأوراق المنخفضة من الحذاء تبقى أوراق مرتفعة أكثر.'),
  ('h2','2. احتفظ بالـ running count'),('p','ابدأ من 0 عندما يُخلط الحذاء. أضف قيمة كل ورقة تراها: أوراقك وأوراق الموزّع وأوراق اللاعبين الآخرين. هذا المجموع هو <b>running count</b>. مجموعة الأوراق الكاملة تساوي 0 تمامًا، وهو اختبار جيد لنفسك.'),
  ('p','نصيحة: عُدّ على شكل أزواج. الورقة المرتفعة والمنخفضة تلغي إحداهما الأخرى، فتعدّ الباقي فقط.'),
  ('h2','3. حوّله إلى true count'),('p','الـ running count بقيمة ‎+6 يعني الكثير مع مجموعة واحدة متبقية والقليل مع ست. اقسم الـ running count على عدد المجموعات المتبقية واحذف الكسور. هذا هو <b>true count</b>. مثال: running count ‎+9 مع 3 مجموعات متبقية يعطي true count ‎+3.'),
  ('p','تقدّر المجموعات المتبقية بالنظر إلى صينية الأوراق المستبعدة. إذا كان فيها 2 من 6 مجموعات، يتبقى نحو 4.'),
  ('h2','4. راهن حسب الـ true count'),('p','عند true count ‎+1 أو أقل راهن بالحد الأدنى. وعندما يرتفع ارفع رهانك. سلّم شائع: ‎+2 = وحدتان، ‎+3 = 4، ‎+4 = 6، ‎+5 أو أكثر = 8 وحدات. من هنا تأتي الأفضلية.'),
  ('h2','5. غيّر لعبك عند قيم معيّنة'),('p','بعض القرارات تتغير مع العدّ، مثل الوقوف على 16 أمام 10 عند true count 0 أو أعلى، وأخذ التأمين عند ‎+3 أو أعلى. تُسمّى هذه <a href="illustrious-18.html">الانحرافات</a>. تعلّم <a href="basic-strategy.html">الاستراتيجية الأساسية</a> أولًا.'),
  ('h2','كيف تتدرّب'),('ol',['سمِّ قيمة الأوراق واحدة تلو الأخرى حتى يصبح ذلك تلقائيًا.','عُدّ مجموعة كاملة في أقل من 60 ثانية (الخبراء يفعلونها في نحو 25).','عُدّ بسرعة طاولة حقيقية مع عدة لاعبين.','أضف الـ true count والرهانات والانحرافات.']),
  ('cta',),
  ('h2','هل عدّ الأوراق قانوني؟'),('p','عدّ الأوراق في ذهنك قانوني عادةً، لأنك تستخدم فقط معلومات يراها الجميع على الطاولة. لكن الكازينوهات شركات خاصة ويمكنها أن تطلب من اللاعب التوقف عن لعب البلاك جاك. تختلف القوانين من بلد لآخر، فتحقّق مما ينطبق حيث تلعب.')]),
 'basic-strategy':dict(t='جدول الاستراتيجية الأساسية للبلاك جاك (6 مجموعات) مع الشرح',d='جدول كامل للاستراتيجية الأساسية في البلاك جاك لست مجموعات: الأيدي الصلبة والليّنة والأزواج، بشرح بسيط ومدرّب مجاني.',h='الاستراتيجية الأساسية في البلاك جاك',b=[
  ('p','الاستراتيجية الأساسية هي القرار الأفضل رياضيًا لكل تركيبة من يدك وورقة الموزّع المكشوفة. حُسبت بمحاكاة حاسوبية وتخفّض أفضلية الكازينو إلى نحو نصف بالمئة. تحتاجها قبل أن يصبح عدّ الأوراق مفيدًا.'),
  ('chart',),
  ('h2','كيف تقرأ الجدول'),('ul',['ابحث عن يدك في العمود الجانبي وعن ورقة الموزّع في الأعلى.','الأيدي <b>الصلبة</b> ليس فيها آص، أو فيها آص يجب أن يُحسب 1.','الأيدي <b>الليّنة</b> فيها آص يُحسب 11، مثل A+6 = 17 ليّنة.','راجع <b>الأزواج</b> أولًا، ثم الليّنة، ثم الصلبة.']),
  ('h2','أهم القواعد'),('ul',['قسّم دائمًا الآصات والثمانيات. لا تقسّم العشرات أو الخمسات أبدًا.','قف على 12–16 صلبة أمام 2–6 للموزّع (اسحب على 12 أمام 2 و3)، لأن الموزّع يتجاوز كثيرًا.','اسحب على 12–16 صلبة أمام 7–A، لأن الموزّع يصل غالبًا إلى 17 أو أكثر.','ضاعف 11 أمام كل شيء عدا الآص، و10 أمام 2–9.','لا تأخذ التأمين أبدًا إن لم تكن تعدّ الأوراق.']),
  ('cta',),('p','عندما تتقن الجدول، الخطوة التالية هي <a href="how-to-count-cards.html">عدّ الأوراق</a> و<a href="illustrious-18.html">الانحرافات</a>.')]),
 'illustrious-18':dict(t='Illustrious 18 وFab 4: انحرافات البلاك جاك حسب true count',d='أثمن انحرافات الاستراتيجية لعادّي الأوراق: Illustrious 18 وFab 4 مع مؤشرات true count.',h='Illustrious 18 وFab 4',b=[
  ('p','عادّو الأوراق لا يغيّرون الرهان فقط. عند قيم معيّنة من true count تتغير أفضل حركة أيضًا. <b>Illustrious 18</b> هي الانحرافات الثمانية عشر الأعلى قيمة، و<b>Fab 4</b> أربع حالات استسلام إضافية. معًا تمنح معظم قيمة الانحرافات.'),
  ('dev',),
  ('h2','كيف تستخدم الجدول'),('p','ابحث عن يدك وورقة الموزّع. إذا كان true count مساويًا للمؤشر أو أعلى منه فقم بالحركة الأولى، وإلا فالثانية. المؤشرات لنظام Hi-Lo بست مجموعات والموزّع يقف على 17 ليّنة.'),
  ('h2','الأهم'),('ul',['<b>التأمين عند ‎+3:</b> أثمن انحراف منفرد.','<b>16 أمام 10:</b> قف عند 0 أو أعلى.','<b>15 أمام 10:</b> قف عند ‎+4 أو أعلى.','<b>10 أمام 10 و11 أمام A:</b> ضاعف عندما يكون العدّ مرتفعًا.']),
  ('cta',),('p','جديد في العدّ؟ ابدأ بـ <a href="how-to-count-cards.html">كيف تعدّ الأوراق</a>.')]),
 })

C['th']=dict(
 name='ไทย',ui=dict(guides='คู่มือ',cta='ฝึกกับ 21Mentor',ctasub='ฟรี ใช้ในเบราว์เซอร์ได้ทันที มีโรงเรียนนับไพ่ แบบฝึกหัด และโค้ชที่ตรวจทุกการตัดสินใจ',open='เปิดเครื่องฝึก',hand='ไพ่ของคุณ',up='ไพ่หงายของดีลเลอร์',hard='มือฮาร์ด',soft='มือซอฟต์',pairs='คู่',H='จั่ว',S='หยุด',D='ดับเบิล ถ้าไม่ได้ให้จั่ว',Ds='ดับเบิล ถ้าไม่ได้ให้หยุด',P='แยก',Dbl='ดับเบิล',rules='กติกา: 6 สำรับ ดีลเลอร์หยุดที่ซอฟต์ 17 ดับเบิลหลังแยกได้ ไม่มีการยอมแพ้',act='การเล่น',at='True count',other='คู่มืออื่น',disc='21Mentor เป็นแอปฝึกที่ใช้คะแนนเสมือน ไม่ใช่คาสิโนและไม่เคยใช้เงินจริง',ins='ประกัน',sur='ยอมแพ้',otherwise='ถ้าไม่ใช่',home='หน้าแรก',fmt='<b>{a}</b> ถ้าไม่ใช่ให้{b}'),
 pages={
 'how-to-count-cards':dict(t='วิธีนับไพ่แบล็คแจ็ค: ระบบ Hi-Lo ทีละขั้น',d='เรียนนับไพ่ตั้งแต่ศูนย์ด้วยระบบ Hi-Lo: ค่าไพ่ running count true count และการวางเดิมพัน พร้อมเครื่องฝึกฟรี',h='วิธีนับไพ่แบล็คแจ็ค',b=[
  ('p','การนับไพ่ไม่ใช่เวทมนตร์ และไม่ต้องมีความจำแบบภาพถ่าย คุณเก็บตัวเลขเดียวไว้ในหัวแล้วปรับตามไพ่ที่แจก เมื่อตัวเลขสูง ไพ่ที่เหลือจะเป็นประโยชน์กับคุณ ระบบที่นิยมที่สุดคือ <b>Hi-Lo</b> และคู่มือนี้จะพาไปทีละขั้น'),
  ('h2','1. ให้ค่ากับไพ่ทุกใบ'),('ul',['<b>2, 3, 4, 5, 6</b> = +1 (ไพ่ต่ำ)','<b>7, 8, 9</b> = 0 (กลาง)','<b>10, J, Q, K, A</b> = −1 (ไพ่สูง)']),
  ('p','ไพ่ต่ำช่วยดีลเลอร์ ไพ่สูงช่วยคุณ: ได้แบล็คแจ็คบ่อยขึ้น (จ่าย 3:2) ดับเบิลแข็งแรงขึ้น และดีลเลอร์แต้มเกินบ่อยขึ้น เมื่อไพ่ต่ำออกจากชู ไพ่สูงที่เหลือก็มากขึ้น'),
  ('h2','2. นับ running count'),('p','เริ่มที่ 0 เมื่อสับชูใหม่ บวกค่าของไพ่ทุกใบที่เห็น ทั้งของคุณ ของดีลเลอร์ และของผู้เล่นคนอื่น ผลรวมคือ <b>running count</b> ไพ่หนึ่งสำรับเต็มรวมได้ 0 พอดี เป็นวิธีทดสอบตัวเองที่ดี'),
  ('p','เคล็ดลับ: นับเป็นคู่ ไพ่สูงหนึ่งใบกับไพ่ต่ำหนึ่งใบหักล้างกัน จึงนับแค่ส่วนที่เหลือ'),
  ('h2','3. แปลงเป็น true count'),('p','running count +6 มีความหมายมากเมื่อเหลือหนึ่งสำรับ และมีความหมายน้อยเมื่อเหลือหกสำรับ ให้หาร running count ด้วยจำนวนสำรับที่เหลือแล้วตัดทศนิยม นั่นคือ <b>true count</b> ตัวอย่าง: running count +9 เหลือ 3 สำรับ ได้ true count +3'),
  ('p','ประเมินจำนวนสำรับที่เหลือได้จากถาดทิ้งไพ่ ถ้ามี 2 จาก 6 สำรับ แปลว่าเหลือประมาณ 4'),
  ('h2','4. วางเดิมพันตาม true count'),('p','เมื่อ true count +1 หรือต่ำกว่า ให้แทงขั้นต่ำ เมื่อสูงขึ้นให้เพิ่มเดิมพัน ขั้นที่นิยม: +2 = 2 หน่วย, +3 = 4, +4 = 6, +5 ขึ้นไป = 8 หน่วย ความได้เปรียบมาจากตรงนี้'),
  ('h2','5. เปลี่ยนการเล่นเมื่อถึงบางค่า'),('p','การตัดสินใจบางอย่างเปลี่ยนตามค่าที่นับ เช่น หยุดที่ 16 เจอ 10 เมื่อ true count 0 ขึ้นไป และซื้อประกันเมื่อ +3 ขึ้นไป เรียกว่า<a href="illustrious-18.html">การเบี่ยงกลยุทธ์</a> ให้เรียน<a href="basic-strategy.html">กลยุทธ์พื้นฐาน</a>ก่อน'),
  ('h2','วิธีฝึก'),('ol',['บอกค่าของไพ่ทีละใบจนทำได้อัตโนมัติ','นับไพ่ทั้งสำรับให้เสร็จภายใน 60 วินาที (มือโปรใช้ราว 25 วินาที)','นับด้วยความเร็วโต๊ะจริงที่มีผู้เล่นหลายคน','เพิ่ม true count การวางเดิมพัน และการเบี่ยงกลยุทธ์']),
  ('cta',),
  ('h2','การนับไพ่ผิดกฎหมายไหม?'),('p','การนับไพ่ในใจโดยทั่วไปไม่ผิดกฎหมาย เพราะคุณใช้เฉพาะข้อมูลที่ทุกคนบนโต๊ะเห็น แต่คาสิโนเป็นธุรกิจเอกชนและอาจขอให้ผู้เล่นหยุดเล่นแบล็คแจ็คได้ กฎหมายแต่ละประเทศต่างกัน โปรดตรวจสอบกฎในที่ที่คุณเล่น')]),
 'basic-strategy':dict(t='ตารางกลยุทธ์พื้นฐานแบล็คแจ็ค (6 สำรับ) พร้อมคำอธิบาย',d='ตารางกลยุทธ์พื้นฐานแบล็คแจ็คฉบับเต็มสำหรับ 6 สำรับ: มือฮาร์ด มือซอฟต์ และไพ่คู่ อธิบายง่าย พร้อมเครื่องฝึกฟรี',h='กลยุทธ์พื้นฐานแบล็คแจ็ค',b=[
  ('p','กลยุทธ์พื้นฐานคือการตัดสินใจที่ดีที่สุดทางคณิตศาสตร์สำหรับทุกการจับคู่ระหว่างไพ่ของคุณกับไพ่หงายของดีลเลอร์ คำนวณด้วยการจำลองทางคอมพิวเตอร์ และลดความได้เปรียบของเจ้ามือเหลือราวครึ่งเปอร์เซ็นต์ คุณต้องรู้สิ่งนี้ก่อนที่การนับไพ่จะมีประโยชน์'),
  ('chart',),
  ('h2','วิธีอ่านตาราง'),('ul',['หาไพ่ของคุณทางซ้าย และไพ่ของดีลเลอร์ด้านบน','มือ<b>ฮาร์ด</b>ไม่มีเอซ หรือมีเอซที่ต้องนับเป็น 1','มือ<b>ซอฟต์</b>มีเอซที่นับเป็น 11 เช่น A+6 = ซอฟต์ 17','ดู<b>คู่</b>ก่อน แล้วจึงซอฟต์ และฮาร์ดเป็นอย่างสุดท้าย']),
  ('h2','กฎที่สำคัญที่สุด'),('ul',['แยกคู่เอซและคู่ 8 เสมอ ไม่แยกคู่ 10 และคู่ 5','หยุดที่ฮาร์ด 12–16 เจอ 2–6 ของดีลเลอร์ (12 จั่วเจอ 2 และ 3) เพราะดีลเลอร์แต้มเกินบ่อย','จั่วที่ฮาร์ด 12–16 เจอ 7–A เพราะดีลเลอร์มักได้ 17 ขึ้นไป','ดับเบิล 11 เจอทุกใบยกเว้นเอซ และ 10 เจอ 2–9','อย่าซื้อประกันถ้าไม่ได้นับไพ่']),
  ('cta',),('p','เมื่อจำตารางได้แล้ว ขั้นต่อไปคือ<a href="how-to-count-cards.html">การนับไพ่</a>และ<a href="illustrious-18.html">การเบี่ยงกลยุทธ์</a>')]),
 'illustrious-18':dict(t='Illustrious 18 และ Fab 4: การเบี่ยงกลยุทธ์แบล็คแจ็คตาม true count',d='การเบี่ยงกลยุทธ์ที่มีค่าที่สุดสำหรับนักนับไพ่: Illustrious 18 และ Fab 4 พร้อมดัชนี true count',h='Illustrious 18 และ Fab 4',b=[
  ('p','นักนับไพ่ไม่ได้เปลี่ยนแค่เดิมพัน ที่ true count บางค่า การเล่นที่ดีที่สุดก็เปลี่ยนด้วย <b>Illustrious 18</b> คือการเบี่ยงสิบแปดแบบที่มีค่าที่สุด และ <b>Fab 4</b> คือการยอมแพ้เพิ่มอีกสี่กรณี รวมกันให้คุณค่าส่วนใหญ่ของการเบี่ยงกลยุทธ์'),
  ('dev',),
  ('h2','วิธีใช้ตาราง'),('p','หาไพ่ของคุณและไพ่ของดีลเลอร์ ถ้า true count เท่ากับหรือสูงกว่าดัชนี ให้ทำการเล่นแรก ถ้าไม่ใช่ให้ทำการเล่นที่สอง ดัชนีใช้กับ Hi-Lo 6 สำรับ ดีลเลอร์หยุดที่ซอฟต์ 17'),
  ('h2','ที่สำคัญที่สุด'),('ul',['<b>ประกันที่ +3:</b> การเบี่ยงเดี่ยวที่มีค่าที่สุด','<b>16 เจอ 10:</b> หยุดเมื่อ 0 ขึ้นไป','<b>15 เจอ 10:</b> หยุดเมื่อ +4 ขึ้นไป','<b>10 เจอ 10 และ 11 เจอ A:</b> ดับเบิลเมื่อค่านับสูง']),
  ('cta',),('p','เพิ่งเริ่มนับไพ่? เริ่มที่<a href="how-to-count-cards.html">วิธีนับไพ่</a>')]),
 })
C['ja']['ui'].update(Dbl='ダブル',fmt='<b>{a}</b>（それ以外は{b}）')
C['zh']['ui'].update(Dbl='加倍',fmt='<b>{a}</b>，否则{b}')
C['zh-tw']['ui'].update(Dbl='加倍',fmt='<b>{a}</b>，否則{b}')
