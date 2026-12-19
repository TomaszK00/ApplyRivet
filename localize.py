"""Generate localized public introductions from reviewed translations (no network)."""
from pathlib import Path
from html import escape
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import build

ROOT = Path(__file__).resolve().parent
LANGUAGES = {"en":"English","pl":"Polski","es":"Español","de":"Deutsch","fr":"Français","pt":"Português","it":"Italiano"}
# Parallel entries: headings, setup, prompts, feature labels, privacy.
KEYS = """headline intro setup start features english_note quick_title quick_intro download attach next copy copy_ok copy_fail install_title modular install_text check checks images templates optional_zip evidence choose_task use_prompt guide_prompt search_prompt cv_prompt apply_prompt interview_prompt compare_prompt feedback_prompt privacy_title privacy licence discussion github""".split()
FEATURE_IDS = ["demo","growth","company","dashboard","feedback","trial","compare"]
DATA = {
"pl": ("""Jesteś kimś więcej niż Twoje stanowisko.
Odkrywaj zawody, sprawdzaj oferty, dopasuj CV i przygotuj się do rozmowy. Zacznij bez CV.
Instalacja
Zacznij
Możliwości
Pełne interaktywne demonstracje i kalkulator są obecnie po angielsku. Skill może odpowiadać w Twoim języku.
Pierwsze uruchomienie
Wybierz jeden sposób. Nie potrzebujesz CV ani danych osobowych.
Pobierz plik Markdown (.md)
W nowym czacie użyj ikony + lub spinacza i załącz pobrany plik. Nie musisz rozpakowywać ZIP-a. Jeśli załączniki nie działają, otwórz plik i wklej cały tekst, o ile mieści się w czacie.
Następnie wklej i wyślij tę wiadomość.
Kopiuj wiadomość
Skopiowano.
Zaznacz tekst i skopiuj go ręcznie.
Instalacja skilla w aplikacji
Pobierz ZIP modularny
Jeśli Twoja aplikacja obsługuje skille, zaimportuj ZIP lub rozpakuj i skopiuj cały folder applyrivet wraz z references/ do katalogu skilli. Włącz ApplyRivet w nowym czacie.
Co powinno się pojawić?
Wersja {version}, pięć głównych opcji oraz opcja 6. Jeśli menu się nie pojawia, sprawdź załącznik lub aktywację skilla. Menu nie potwierdza dostępu do kont.
Przykładowe ilustracje po angielsku. Twój interfejs może wyglądać inaczej.
Opcjonalne szablony do prywatnych zapisów
Opcjonalny ZIP standalone
Wypróbuj ApplyRivet
Wybierz cel i skopiuj polecenie do czatu z aktywnym skillem.
Kopiuj polecenie
Pokieruj mną. Zadawaj po jednym pytaniu. Mogę pominąć pytanie lub użyć fikcyjnego przykładu.
Pomóż mi znaleźć aktualne oferty. Pytaj po kolei o brakujące kryteria wyszukiwania.
Pomóż mi dopasować CV do wybranej oferty, używając tylko potwierdzonych faktów. Zachowaj oryginał.
Pomóż mi przygotować list motywacyjny. Niczego nie zapisuj, nie przesyłaj ani nie wysyłaj.
Zadaj mi jedno pytanie rekrutacyjne dla wybranej roli. Poczekaj na odpowiedź.
Porównaj dwie oferty na podstawie anonimowych warunków. Wskaż brakujące założenia przed obliczeniami.
Pomóż mi przeanalizować zanonimizowane opinie rekruterów i zaplanować jedną zmianę na 14 dni. Nie wnioskuj z ciszy.
Prywatność i licencja
Ta strona działa w przeglądarce, nie zbiera CV, nie śledzi użytkowników ani nie wysyła aplikacji. Zewnętrzne aplikacje AI mają własne zasady. Każda wysyłka wymaga świeżej zgody po podglądzie.
Licencja 1.2 zezwala osobom prywatnym na własny użytek niekomercyjny, w tym szukanie płatnej pracy. Każda organizacja (także szkoła, fundacja i urząd pracy) oraz użytek komercyjny wymagają odrębnej pisemnej zgody właściciela. Za zgodą bliskiej osoby lub znajomego możesz bezpłatnie pomóc w szukaniu pracy. Osoby prywatne mogą bezpłatnie przekazywać sobie kopie z pełną licencją. Udostępniane modyfikacje wymagają własnej nazwy, oznaczenia jako nieoficjalne i usunięcia oryginalnego logo z identyfikacji wizualnej.
Dyskusje i opinie
Kod i wydania na GitHubie""", "Odkrywaj zawody|Znajdź lub sprawdź pracę|Dopasuj CV|Przygotuj aplikację|Ćwicz rozmowę|Porównaj oferty|Przeanalizuj odpowiedzi",
"Career DNA|Symulator kariery|Bezpieczeństwo ofert|Panel aplikacji|Informacje zwrotne|Ocena eksperymentu CV|Kalkulator zmiany pracy",
"Odkryj trzy ścieżki kariery na podstawie jednego doświadczenia.|Sprawdź, co zmieni nauka nowych umiejętności.|Oceń fikcyjnego pracodawcę i kanał rekrutacji.|Porównaj potwierdzone wysyłki i odpowiedzi.|Zaplanuj jedną zmianę na 14 dni.|Sprawdź, czy wyniki eksperymentu CV są porównywalne.|Porównaj wynagrodzenie, świadczenia, czas pracy i dojazdy.",
"Używaj ApplyRivet w tym czacie. Podaj odczytaną wersję i pokaż menu główne po polsku. Jeśli nie możesz odczytać instrukcji, powiedz, czego brakuje. Niczego nie wyszukuj, nie wysyłaj ani nie zapisuj."),
"es": ("""Eres mucho más que tu puesto de trabajo.
Descubre profesiones, comprueba ofertas, adapta tu CV y prepárate para entrevistas. Empieza sin CV.
Instalación
Empezar
Funciones
Las demostraciones interactivas completas y la calculadora están actualmente en inglés. El asistente puede responder en tu idioma.
Primeros pasos
Elige un método. No necesitas CV ni datos personales.
Descargar archivo Markdown (.md)
Abre un chat nuevo, pulsa + o el clip y adjunta el archivo descargado. No necesitas descomprimir un ZIP. Si no puedes adjuntar archivos, abre el archivo y pega todo el texto si cabe en el chat.
Después, pega y envía este mensaje.
Copiar mensaje
Copiado.
Selecciona el texto y cópialo manualmente.
Instalar la habilidad en tu aplicación
Descargar ZIP modular
Si tu aplicación admite habilidades, importa el ZIP o extráelo y copia toda la carpeta applyrivet, incluido references/, en el directorio de habilidades. Activa ApplyRivet en un chat nuevo.
¿Qué deberías ver?
La versión {version}, cinco opciones principales y la opción 6. Si no aparece el menú, comprueba el archivo adjunto o la activación de la habilidad. El menú no confirma acceso a cuentas.
Ilustraciones de ejemplo en inglés. Tu aplicación puede tener otro aspecto.
Plantillas opcionales para registros privados
ZIP independiente opcional
Prueba ApplyRivet
Elige un objetivo y copia la instrucción en el chat con la habilidad activa.
Copiar instrucción
Guíame. Haz una pregunta cada vez. Puedo omitir una pregunta o usar un ejemplo ficticio.
Ayúdame a encontrar ofertas actuales. Pregunta por los criterios de búsqueda que falten, uno cada vez.
Ayúdame a adaptar mi CV a una oferta usando solo hechos confirmados. Conserva el original.
Ayúdame a redactar una carta de presentación. No guardes, subas ni envíes nada.
Hazme una pregunta de entrevista para mi puesto objetivo. Espera mi respuesta.
Compara dos ofertas con condiciones anónimas. Señala los datos que faltan antes de calcular.
Ayúdame a revisar comentarios anonimizados y a planear un cambio durante 14 días. No saques conclusiones del silencio.
Privacidad y licencia
Esta página funciona en el navegador, no recoge CV, no rastrea usuarios ni envía candidaturas. Las aplicaciones de IA externas tienen sus propias políticas. Cada envío necesita una nueva aprobación tras revisar la vista previa.
La licencia 1.2 permite el uso personal no comercial por particulares, incluida la búsqueda de empleo remunerado. Toda organización (incluidas escuelas, fundaciones y servicios públicos de empleo) y todo uso comercial requieren autorización escrita aparte. Puedes ayudar gratis a familiares, amigos y conocidos con su permiso. Los particulares pueden compartir copias gratuitas con la licencia completa. Las versiones modificadas compartidas deben usar otro nombre, identificarse como no oficiales y prescindir del logotipo original como marca.
Debates y opiniones
Código y versiones en GitHub""","Explorar profesiones|Buscar o comprobar empleo|Adaptar mi CV|Preparar una candidatura|Practicar una entrevista|Comparar ofertas|Revisar respuestas",
"ADN profesional|Simulador de carrera|Seguridad de las ofertas|Panel de candidaturas|Comentarios de selección|Evaluación de una prueba de CV|Calculadora de cambio de empleo",
"Explora tres caminos profesionales a partir de una experiencia.|Comprueba qué cambiaría una nueva habilidad.|Evalúa una empresa ficticia y su canal de selección.|Compara envíos confirmados y respuestas.|Planifica un cambio durante 14 días.|Comprueba si los resultados de una prueba de CV son comparables.|Compara sueldo, beneficios, tiempo y desplazamiento.",
"Usa ApplyRivet en este chat. Indica la versión que puedes leer y muestra el menú principal en español. Si no puedes leer las instrucciones, dime qué falta. No busques, envíes ni guardes nada."),
"de": ("""Du bist mehr als deine Berufsbezeichnung.
Entdecke Berufe, prüfe Stellenangebote, passe deinen Lebenslauf an und übe Vorstellungsgespräche. Starte ohne Lebenslauf.
Installation
Loslegen
Funktionen
Die vollständigen interaktiven Demos und der Rechner sind derzeit auf Englisch. Der Assistent kann in deiner Sprache antworten.
Erste Schritte
Wähle eine Methode. Du brauchst weder einen Lebenslauf noch persönliche Daten.
Markdown-Datei (.md) herunterladen
Öffne einen neuen Chat, klicke auf + oder die Büroklammer und füge die heruntergeladene Datei an. Entpacken ist nicht nötig. Falls Anhänge fehlen, öffne die Datei und füge den gesamten Text ein, sofern er in den Chat passt.
Füge anschließend diese Nachricht ein und sende sie.
Nachricht kopieren
Kopiert.
Markiere den Text und kopiere ihn manuell.
Skill in deiner App installieren
Modulares ZIP herunterladen
Wenn deine App Skills unterstützt, importiere das ZIP oder entpacke es und kopiere den gesamten Ordner applyrivet einschließlich references/ ins Skill-Verzeichnis. Aktiviere ApplyRivet in einem neuen Chat.
Was sollte erscheinen?
Version {version}, fünf Hauptoptionen und Option 6. Falls das Menü fehlt, prüfe den Anhang oder die Aktivierung. Das Menü bestätigt keinen Kontozugriff.
Beispielbilder auf Englisch. Deine App kann anders aussehen.
Optionale Vorlagen für private Aufzeichnungen
Optionales eigenständiges ZIP
ApplyRivet ausprobieren
Wähle ein Ziel und kopiere die Anweisung in den Chat mit aktiviertem Skill.
Anweisung kopieren
Führe mich. Stelle jeweils eine Frage. Ich kann Fragen überspringen oder fiktive Beispiele nutzen.
Hilf mir, aktuelle Stellen zu finden. Frage nacheinander nach fehlenden Suchkriterien.
Hilf mir, meinen Lebenslauf nur mit bestätigten Fakten an eine Stelle anzupassen. Bewahre das Original.
Hilf mir, ein Anschreiben zu entwerfen. Speichere, lade oder sende nichts.
Stelle mir eine Interviewfrage für meine Zielstelle. Warte auf meine Antwort.
Vergleiche zwei Angebote anhand anonymisierter Bedingungen. Nenne fehlende Annahmen vor der Berechnung.
Hilf mir, anonymisiertes Feedback zu prüfen und eine Änderung für 14 Tage zu planen. Ziehe keine Schlüsse aus Schweigen.
Datenschutz und Lizenz
Diese Seite läuft im Browser, erfasst keine Lebensläufe, verfolgt keine Nutzer und sendet keine Bewerbungen. Externe KI-Apps haben eigene Regeln. Jeder Versand erfordert eine neue Zustimmung nach der Vorschau.
Lizenz 1.2 erlaubt Privatpersonen die persönliche nichtkommerzielle Nutzung einschließlich der Suche nach bezahlter Arbeit. Jede Organisation (auch Schulen, Stiftungen und Arbeitsämter) sowie jede kommerzielle Nutzung erfordern eine gesonderte schriftliche Genehmigung. Mit Zustimmung darfst du Angehörigen, Freunden und Bekannten kostenlos helfen. Privatpersonen dürfen Kopien mit vollständiger Lizenz kostenlos weitergeben. Geteilte Änderungen benötigen einen eigenen Namen und den Hinweis „inoffiziell“. Das ursprüngliche Logo darf nicht als Marke dienen.
Diskussionen und Feedback
Code und Versionen auf GitHub""","Berufe entdecken|Stellen finden oder prüfen|Lebenslauf anpassen|Bewerbung vorbereiten|Interview üben|Angebote vergleichen|Antworten auswerten",
"Karriere-DNA|Karrieresimulator|Sichere Stellenangebote|Bewerbungsübersicht|Bewerbungsfeedback|Auswertung eines Lebenslauf-Tests|Jobwechsel-Rechner",
"Entdecke drei Karrierewege anhand einer Erfahrung.|Prüfe, was eine neue Fähigkeit ändern würde.|Bewerte einen fiktiven Arbeitgeber und seinen Bewerbungsweg.|Vergleiche bestätigte Bewerbungen und Antworten.|Plane eine Änderung für 14 Tage.|Prüfe die Vergleichbarkeit von Lebenslauf-Tests.|Vergleiche Gehalt, Leistungen, Arbeitszeit und Arbeitsweg.",
"Verwende ApplyRivet in diesem Chat. Nenne die lesbare Version und zeige das Hauptmenü auf Deutsch. Falls du die Anweisungen nicht lesen kannst, sage, was fehlt. Suche, sende und speichere nichts."),
"fr": ("""Vous êtes bien plus que votre intitulé de poste.
Explorez des métiers, vérifiez des offres, adaptez votre CV et préparez vos entretiens. Commencez sans CV.
Installation
Commencer
Fonctionnalités
Les démonstrations interactives complètes et le calculateur sont actuellement en anglais. L’assistant peut répondre dans votre langue.
Premiers pas
Choisissez une méthode. Aucun CV ni renseignement personnel nécessaire.
Télécharger le fichier Markdown (.md)
Ouvrez une nouvelle conversation, utilisez + ou le trombone et joignez le fichier téléchargé. Aucune archive à décompresser. Si les pièces jointes sont indisponibles, ouvrez le fichier et collez tout son texte si la conversation le permet.
Collez puis envoyez ce message.
Copier le message
Copié.
Sélectionnez le texte et copiez-le manuellement.
Installer la compétence dans votre application
Télécharger le ZIP modulaire
Si votre application prend en charge les compétences, importez le ZIP ou décompressez-le et copiez tout le dossier applyrivet, y compris references/, dans le répertoire des compétences. Activez ApplyRivet dans une nouvelle conversation.
Que devez-vous voir ?
La version {version}, cinq options principales et l’option 6. Si le menu est absent, vérifiez le fichier joint ou l’activation. Le menu ne confirme aucun accès à un compte.
Illustrations en anglais. Votre application peut avoir un aspect différent.
Modèles facultatifs pour fichiers privés
ZIP autonome facultatif
Essayer ApplyRivet
Choisissez un objectif et copiez la consigne dans la conversation où la compétence est active.
Copier la consigne
Guidez-moi. Posez une question à la fois. Je peux passer une question ou utiliser un exemple fictif.
Aidez-moi à trouver des offres actuelles. Demandez les critères de recherche manquants, un à la fois.
Aidez-moi à adapter mon CV à une offre en utilisant uniquement des faits confirmés. Conservez l’original.
Aidez-moi à rédiger une lettre de motivation. N’enregistrez, ne téléversez et n’envoyez rien.
Posez-moi une question d’entretien pour le poste visé. Attendez ma réponse.
Comparez deux offres aux conditions anonymisées. Signalez les hypothèses manquantes avant de calculer.
Aidez-moi à examiner des retours anonymisés et à prévoir un changement pendant 14 jours. Ne tirez aucune conclusion du silence.
Confidentialité et licence
Cette page fonctionne dans le navigateur, ne collecte pas de CV, ne suit pas les utilisateurs et n’envoie pas de candidature. Les applications d’IA externes ont leurs propres règles. Chaque envoi exige un nouvel accord après aperçu.
La licence 1.2 autorise l’usage personnel non commercial par les particuliers, y compris la recherche d’emploi rémunéré. Tout organisme (y compris écoles, fondations et services publics de l’emploi) et tout usage commercial nécessitent une autorisation écrite distincte. Vous pouvez aider gratuitement vos proches et connaissances avec leur accord. Les particuliers peuvent partager gratuitement des copies avec la licence complète. Les versions modifiées diffusées doivent porter un autre nom, être signalées comme non officielles et ne pas utiliser le logo original comme marque.
Discussions et avis
Code et versions sur GitHub""","Explorer les métiers|Trouver ou vérifier un emploi|Adapter mon CV|Préparer une candidature|S’entraîner à un entretien|Comparer des offres|Analyser les réponses",
"ADN professionnel|Simulateur de carrière|Sécurité des offres|Tableau des candidatures|Retours sur les candidatures|Évaluation d’un essai de CV|Calculateur de changement d’emploi",
"Explorez trois parcours à partir d’une expérience.|Voyez ce que changerait une nouvelle compétence.|Évaluez un employeur fictif et son canal de recrutement.|Comparez les envois confirmés et les réponses.|Planifiez un changement pendant 14 jours.|Vérifiez si les résultats d’un essai de CV sont comparables.|Comparez salaire, avantages, temps de travail et trajet.",
"Utilisez ApplyRivet dans cette conversation. Indiquez la version que vous pouvez lire et affichez le menu principal en français. Si vous ne pouvez pas lire les instructions, indiquez ce qui manque. Ne recherchez, n’envoyez et n’enregistrez rien."),
"pt": ("""Você é muito mais do que o seu cargo.
Descubra profissões, verifique vagas, adapte seu currículo e prepare-se para entrevistas. Comece sem currículo.
Instalação
Começar
Recursos
As demonstrações interativas completas e a calculadora estão atualmente em inglês. O assistente pode responder no seu idioma.
Primeiros passos
Escolha um método. Não é necessário currículo nem dados pessoais.
Baixar arquivo Markdown (.md)
Abra uma nova conversa, use + ou o clipe e anexe o arquivo baixado. Não é preciso extrair um ZIP. Se os anexos não estiverem disponíveis, abra o arquivo e cole todo o texto se couber na conversa.
Depois, cole e envie esta mensagem.
Copiar mensagem
Copiado.
Selecione o texto e copie manualmente.
Instalar a habilidade no aplicativo
Baixar ZIP modular
Se o aplicativo aceita habilidades, importe o ZIP ou extraia e copie a pasta applyrivet inteira, incluindo references/, para o diretório de habilidades. Ative ApplyRivet em uma nova conversa.
O que deve aparecer?
A versão {version}, cinco opções principais e a opção 6. Se o menu não aparecer, confira o anexo ou a ativação. O menu não confirma acesso a contas.
Ilustrações de exemplo em inglês. Seu aplicativo pode ter outra aparência.
Modelos opcionais para registros privados
ZIP independente opcional
Experimente ApplyRivet
Escolha um objetivo e copie a instrução na conversa com a habilidade ativa.
Copiar instrução
Oriente-me. Faça uma pergunta por vez. Posso pular uma pergunta ou usar um exemplo fictício.
Ajude-me a encontrar vagas atuais. Pergunte pelos critérios de busca que faltam, um de cada vez.
Ajude-me a adaptar meu currículo a uma vaga usando apenas fatos confirmados. Preserve o original.
Ajude-me a preparar uma carta de apresentação. Não salve, carregue nem envie nada.
Faça uma pergunta de entrevista para a vaga pretendida. Aguarde minha resposta.
Compare duas ofertas com condições anônimas. Aponte as informações que faltam antes de calcular.
Ajude-me a analisar comentários anonimizados e planejar uma mudança por 14 dias. Não tire conclusões do silêncio.
Privacidade e licença
Esta página funciona no navegador, não coleta currículos, não rastreia usuários nem envia candidaturas. Aplicativos externos de IA têm suas próprias políticas. Cada envio exige nova aprovação após a prévia.
A licença 1.2 permite uso pessoal não comercial por indivíduos, inclusive a busca de emprego remunerado. Toda organização (inclusive escolas, fundações e serviços públicos de emprego) e todo uso comercial exigem autorização escrita separada. Você pode ajudar familiares, amigos e conhecidos gratuitamente com o consentimento deles. Pessoas físicas podem compartilhar cópias gratuitas com a licença completa. Versões modificadas compartilhadas devem ter nome próprio, indicar que não são oficiais e não usar o logotipo original como marca.
Discussões e opiniões
Código e versões no GitHub""","Explorar profissões|Buscar ou verificar vagas|Adaptar meu currículo|Preparar candidatura|Praticar entrevista|Comparar ofertas|Analisar respostas",
"DNA profissional|Simulador de carreira|Segurança das vagas|Painel de candidaturas|Retorno das candidaturas|Avaliação de teste de currículo|Calculadora de mudança de emprego",
"Explore três caminhos profissionais a partir de uma experiência.|Veja o que uma nova habilidade mudaria.|Avalie um empregador fictício e seu canal de recrutamento.|Compare envios confirmados e respostas.|Planeje uma mudança por 14 dias.|Confira se resultados de um teste de currículo são comparáveis.|Compare salário, benefícios, tempo de trabalho e deslocamento.",
"Use ApplyRivet nesta conversa. Informe a versão que consegue ler e mostre o menu principal em português. Se não conseguir ler as instruções, diga o que falta. Não pesquise, envie nem salve nada."),
"it": ("""Sei molto più del tuo titolo professionale.
Esplora professioni, verifica offerte, adatta il CV e preparati ai colloqui. Inizia senza CV.
Installazione
Inizia
Funzionalità
Le dimostrazioni interattive complete e il calcolatore sono attualmente in inglese. L’assistente può rispondere nella tua lingua.
Primi passi
Scegli un metodo. Non servono CV o dati personali.
Scarica il file Markdown (.md)
Apri una nuova chat, usa + o la graffetta e allega il file scaricato. Non serve estrarre un archivio ZIP. Se gli allegati non sono disponibili, apri il file e incolla tutto il testo se entra nella chat.
Poi incolla e invia questo messaggio.
Copia il messaggio
Copiato.
Seleziona il testo e copialo manualmente.
Installa la skill nell’app
Scarica lo ZIP modulare
Se l’app supporta le skill, importa lo ZIP o estrailo e copia tutta la cartella applyrivet, incluso references/, nella directory delle skill. Attiva ApplyRivet in una nuova chat.
Cosa dovresti vedere?
Versione {version}, cinque opzioni principali e l’opzione 6. Se il menu non appare, controlla l’allegato o l’attivazione. Il menu non conferma l’accesso agli account.
Illustrazioni di esempio in inglese. La tua app può avere un aspetto diverso.
Modelli facoltativi per registri privati
ZIP autonomo facoltativo
Prova ApplyRivet
Scegli un obiettivo e copia l’istruzione nella chat con la skill attiva.
Copia l’istruzione
Guidami. Fai una domanda alla volta. Posso saltare una domanda o usare un esempio fittizio.
Aiutami a trovare offerte attuali. Chiedi i criteri di ricerca mancanti, uno alla volta.
Aiutami ad adattare il CV a un’offerta usando solo fatti confermati. Conserva l’originale.
Aiutami a scrivere una lettera di presentazione. Non salvare, caricare o inviare nulla.
Fammi una domanda da colloquio per il ruolo desiderato. Aspetta la mia risposta.
Confronta due offerte con condizioni anonime. Indica i dati mancanti prima di calcolare.
Aiutami a esaminare feedback anonimizzati e a pianificare un cambiamento per 14 giorni. Non trarre conclusioni dal silenzio.
Privacy e licenza
Questa pagina funziona nel browser, non raccoglie CV, non traccia gli utenti e non invia candidature. Le app di IA esterne hanno regole proprie. Ogni invio richiede una nuova approvazione dopo l’anteprima.
La licenza 1.2 consente l’uso personale non commerciale da parte di privati, inclusa la ricerca di lavoro retribuito. Ogni organizzazione (incluse scuole, fondazioni e servizi pubblici per l’impiego) e ogni uso commerciale richiedono un’autorizzazione scritta distinta. Puoi aiutare gratuitamente familiari, amici e conoscenti con il loro consenso. I privati possono condividere copie gratuite con la licenza completa. Le versioni modificate condivise devono avere un nome diverso, essere indicate come non ufficiali e non usare il logo originale come marchio.
Discussioni e opinioni
Codice e versioni su GitHub""","Esplorare professioni|Trovare o verificare offerte|Adattare il CV|Preparare una candidatura|Esercitarsi per un colloquio|Confrontare offerte|Esaminare le risposte",
"DNA professionale|Simulatore di carriera|Sicurezza delle offerte|Pannello candidature|Feedback sulle candidature|Valutazione di una prova del CV|Calcolatore per il cambio di lavoro",
"Esplora tre percorsi professionali da un’esperienza.|Scopri cosa cambierebbe una nuova competenza.|Valuta un datore fittizio e il suo canale di selezione.|Confronta candidature confermate e risposte.|Pianifica un cambiamento per 14 giorni.|Controlla se i risultati di una prova del CV sono comparabili.|Confronta retribuzione, benefit, orari e tragitto.",
"Usa ApplyRivet in questa chat. Indica la versione che riesci a leggere e mostra il menu principale in italiano. Se non puoi leggere le istruzioni, dimmi cosa manca. Non cercare, inviare o salvare nulla.")
}

MENUS = {
"pl": "Znajdź role pasujące do mojego doświadczenia|Odkryj Career DNA i nieoczekiwane role|Dopasuj CV|Przygotuj aplikację lub list motywacyjny|Przećwicz rozmowę kwalifikacyjną|Więcej opcji|Utwórz lub odśwież profil kariery|Przeprowadź wywiad o umiejętnościach|Zmapuj umiejętności i zaplanuj uzupełnienie luk|Sprawdź wynagrodzenia|Zmień branżę|Zaskocz mnie|Oceń ogłoszenie|Sprawdź prywatność CV lub wiarygodność oferty|Kalkulator zmiany pracy i całkowite wynagrodzenie|Panel kariery, aplikacje i przypomnienia|Zarządzaj preferencjami, wagami lub alertami|Importuj lub eksportuj prywatne dane|Sprawdź dostępne możliwości|Sprawdź firmę i bezpieczeństwo oferty|Rozwój kariery i nauka|Informacje zwrotne i plan poprawy na 14 dni|Oceń eksperyment z CV",
"es": "Encontrar puestos acordes con mi experiencia|Descubrir mi ADN profesional y puestos inesperados|Adaptar mi CV|Preparar candidatura o carta de presentación|Practicar una entrevista|Más opciones|Crear o actualizar mi perfil profesional|Entrevistarme sobre mis habilidades|Mapear habilidades y planear cómo cubrir carencias|Analizar salarios|Cambiar de profesión|Sorpréndeme|Evaluar un anuncio|Revisar la privacidad del CV o verificar una oferta|Calculadora de cambio de empleo y remuneración total|Panel profesional, seguimiento y recordatorios|Gestionar preferencias, pesos o alertas|Importar o exportar mis datos privados|Comprobar capacidades disponibles|Investigar empresas y seguridad laboral|Desarrollo profesional y aprendizaje|Comentarios y plan de mejora de 14 días|Evaluar una prueba de CV",
"de": "Passende Stellen zu meiner Erfahrung finden|Karriere-DNA und unerwartete Berufe entdecken|Lebenslauf anpassen|Bewerbung oder Anschreiben vorbereiten|Vorstellungsgespräch üben|Weitere Optionen|Karriereprofil erstellen oder aktualisieren|Interview zu meinen Fähigkeiten|Fähigkeiten erfassen und Lücken planen|Gehälter analysieren|Beruf wechseln|Überrasche mich|Stellenanzeige bewerten|Datenschutz des Lebenslaufs oder Stelle prüfen|Jobwechsel-Rechner und Gesamtvergütung|Karriereübersicht, Bewerbungen und Wiedervorlagen|Präferenzen, Gewichtungen oder Benachrichtigungen verwalten|Private Daten importieren oder exportieren|Verfügbare Funktionen prüfen|Unternehmen und Stellensicherheit prüfen|Karriereentwicklung und Lernen|Bewerbungsfeedback und 14-Tage-Plan|Lebenslauf-Test auswerten",
"fr": "Trouver des postes adaptés à mon expérience|Découvrir mon ADN professionnel et des postes inattendus|Adapter mon CV|Préparer une candidature ou une lettre de motivation|S’entraîner à un entretien|Plus d’options|Créer ou actualiser mon profil professionnel|M’interroger sur mes compétences|Cartographier mes compétences et planifier les lacunes|Analyser les salaires|Changer de métier|Surprenez-moi|Évaluer une annonce|Vérifier la confidentialité du CV ou une offre|Calculateur de changement d’emploi et rémunération globale|Tableau professionnel, suivi des candidatures et relances|Gérer préférences, pondérations ou alertes|Importer ou exporter mes données privées|Vérifier les capacités disponibles|Vérifier une entreprise et la sécurité d’une offre|Évolution professionnelle et apprentissage|Retours et plan d’amélioration sur 14 jours|Évaluer un essai de CV",
"pt": "Encontrar vagas compatíveis com minha experiência|Descobrir meu DNA profissional e funções inesperadas|Adaptar meu currículo|Preparar candidatura ou carta de apresentação|Praticar entrevista|Mais opções|Criar ou atualizar meu perfil profissional|Entrevistar-me sobre minhas habilidades|Mapear habilidades e planejar lacunas|Analisar salários|Mudar de carreira|Surpreenda-me|Avaliar anúncio|Conferir privacidade do currículo ou verificar vaga|Calculadora de mudança de emprego e remuneração total|Painel profissional, acompanhamento e lembretes|Gerenciar preferências, pesos ou alertas|Importar ou exportar meus dados privados|Verificar capacidades disponíveis|Investigar empresa e segurança da vaga|Desenvolvimento profissional e aprendizagem|Retorno e plano de melhoria de 14 dias|Avaliar um teste de currículo",
"it": "Trovare ruoli adatti alla mia esperienza|Scoprire il mio DNA professionale e ruoli inattesi|Adattare il CV|Preparare candidatura o lettera di presentazione|Esercitarsi per un colloquio|Altre opzioni|Creare o aggiornare il profilo professionale|Intervistarmi sulle competenze|Mappare le competenze e pianificare le lacune|Analizzare gli stipendi|Cambiare carriera|Sorprendimi|Valutare un annuncio|Controllare la privacy del CV o verificare un’offerta|Calcolatore del cambio di lavoro e retribuzione totale|Pannello carriera, candidature e promemoria|Gestire preferenze, pesi o avvisi|Importare o esportare i dati privati|Controllare le capacità disponibili|Esaminare azienda e sicurezza dell’offerta|Sviluppo professionale e apprendimento|Feedback e piano di miglioramento di 14 giorni|Valutare una prova del CV"
}
MENU_LABELS = {"pl":"Wszystkie 23 opcje", "es":"Las 23 opciones", "de":"Alle 23 Optionen", "fr":"Les 23 options", "pt":"As 23 opções", "it":"Tutte le 23 opzioni"}
OPEN_LABELS = {"pl":"Otwórz demo (EN)", "es":"Abrir demo (EN)", "de":"Demo öffnen (EN)", "fr":"Ouvrir la démo (EN)", "pt":"Abrir demo (EN)", "it":"Apri demo (EN)"}
LANG_LABELS = {"en":"Languages","pl":"Języki","es":"Idiomas","de":"Sprachen","fr":"Langues","pt":"Idiomas","it":"Lingue"}

def language_nav(current):
    links=[]
    for code,name in LANGUAGES.items():
        target="index.html" if code=="en" else code+".html"
        selected=' aria-current="page"' if code==current else ''
        links.append(f'<a href="{target}" lang="{code}" hreflang="{code}"{selected}>{escape(name)}</a>')
    return '<div class="language-nav" role="navigation" aria-label="'+LANG_LABELS[current]+'">'+''.join(links)+'</div>'

# A single public badge key for all seven landing pages. The offline calculator
# deliberately stays network-free. No visitor-specific value is part of the URL.
COUNTER_URL = "https://hits.sh/tomaszk00.github.io/ApplyRivet.svg"
COUNTER_PRIVACY = "https://hits.sh/privacy/"
COUNTER_TEXT = {
    "en": ("Page views", "Shared approximate view count across all language pages; not unique visitors. Hits.sh provides the badge without cookies or IP tracking, according to its policy."),
    "pl": ("Wyświetlenia strony", "Wspólna, przybliżona liczba wyświetleń wszystkich wersji językowych, nie unikalnych osób. Licznik Hits.sh według polityki dostawcy nie używa cookies ani nie śledzi adresów IP."),
    "es": ("Visitas a la página", "Recuento aproximado compartido entre todos los idiomas; no mide visitantes únicos. Según su política, Hits.sh no usa cookies ni rastrea direcciones IP."),
    "de": ("Seitenaufrufe", "Ungefähre gemeinsame Aufrufzahl aller Sprachversionen; keine eindeutigen Besucher. Laut Richtlinie verwendet Hits.sh keine Cookies und verfolgt keine IP-Adressen."),
    "fr": ("Pages vues", "Total approximatif commun à toutes les langues, pas de visiteurs uniques. Selon sa politique, Hits.sh n'utilise pas de cookies et ne suit pas les adresses IP."),
    "pt": ("Visualizações da página", "Contagem aproximada compartilhada entre todos os idiomas; não mede visitantes únicos. Segundo sua política, Hits.sh não usa cookies nem rastreia endereços IP."),
    "it": ("Visualizzazioni della pagina", "Conteggio approssimativo condiviso tra tutte le lingue, non dei visitatori unici. Secondo la sua informativa, Hits.sh non usa cookie né traccia indirizzi IP."),
}

def counter_markup(lang):
    label, note = COUNTER_TEXT[lang]
    return (f'<div class="visit-counter"><img src="{COUNTER_URL}?label=Page%20views&amp;color=006654" '
            f'alt="{escape(label)} (Hits.sh)" referrerpolicy="no-referrer" loading="eager" id="visitCounter">'
            f'<p>{escape(note)} <a href="{COUNTER_PRIVACY}" rel="noreferrer">Hits.sh – Privacy</a></p></div>')

SPONSOR_URL = "https://github.com/sponsors/TomaszK00"
SPONSOR_NAV = {"en":"Sponsor","pl":"Wesprzyj","es":"Patrocina","de":"Unterstützen","fr":"Soutenir","pt":"Apoiar","it":"Sostieni"}
SPONSOR_TEXT = {
    "en": ("Support ApplyRivet", "If ApplyRivet helps you, you can voluntarily support its ongoing development, testing, documentation and translations. Sponsorship is not required to use the skill for personal, noncommercial job searches. You can also help by sharing feedback or reporting issues.", "Sponsor on GitHub"),
    "pl": ("Wesprzyj ApplyRivet", "Jeśli ApplyRivet Ci pomaga, możesz dobrowolnie wesprzeć jego rozwój, testy, dokumentację i tłumaczenia. Wsparcie finansowe nie jest wymagane do korzystania ze skilla w osobistych, niekomercyjnych poszukiwaniach pracy. Możesz też pomóc, dzieląc się opinią lub zgłaszając błędy.", "Wesprzyj na GitHub"),
    "es": ("Apoya ApplyRivet", "Si ApplyRivet te resulta útil, puedes apoyar voluntariamente su desarrollo, pruebas, documentación y traducciones. No es necesario patrocinar para usar la habilidad en búsquedas de empleo personales y no comerciales. También puedes compartir comentarios o informar de errores.", "Patrocina en GitHub"),
    "de": ("ApplyRivet unterstützen", "Wenn dir ApplyRivet hilft, kannst du freiwillig die Entwicklung, Tests, Dokumentation und Übersetzungen unterstützen. Für die persönliche, nichtkommerzielle Jobsuche ist kein Sponsoring erforderlich. Auch Feedback und Fehlermeldungen helfen.", "Auf GitHub unterstützen"),
    "fr": ("Soutenir ApplyRivet", "Si ApplyRivet vous aide, vous pouvez soutenir volontairement son développement, ses tests, sa documentation et ses traductions. Aucun don n'est nécessaire pour utiliser le skill dans une recherche d'emploi personnelle et non commerciale. Vos avis et signalements sont également utiles.", "Soutenir sur GitHub"),
    "pt": ("Apoie o ApplyRivet", "Se o ApplyRivet ajuda você, pode apoiar voluntariamente seu desenvolvimento, testes, documentação e traduções. O patrocínio não é necessário para usar a habilidade na busca de emprego pessoal e não comercial. Você também pode compartilhar opiniões ou relatar erros.", "Apoiar no GitHub"),
    "it": ("Sostieni ApplyRivet", "Se ApplyRivet ti aiuta, puoi sostenere volontariamente lo sviluppo, i test, la documentazione e le traduzioni. La sponsorizzazione non è necessaria per usare lo skill nella ricerca di lavoro personale e non commerciale. Puoi anche condividere opinioni o segnalare errori.", "Sostieni su GitHub"),
}

def sponsor_markup(lang):
    heading, note, button = SPONSOR_TEXT[lang]
    return (f'<section id="support" class="support-section"><div class="wrap"><div class="support-card">'
            f'<h2>{escape(heading)}</h2><p>{escape(note)}</p>'
            f'<a class="primary" href="{SPONSOR_URL}" rel="noreferrer">{escape(button)} →</a></div></div></section>')

LANG_CSS="""
.language-nav{display:flex;flex-wrap:wrap;gap:8px 16px;padding:14px 0;border-bottom:1px solid #ffffff29;font-size:14px}
.language-nav a{color:#d2e5ec;text-decoration:none}
.language-nav a[aria-current=page]{color:#3df1ce;font-weight:bold;text-decoration:underline}
.language-nav a:hover{text-decoration:underline}
"""

def render(lang):
    raw, menu, titles, descriptions, first = DATA[lang]
    t = dict(zip(KEYS,raw.splitlines(),strict=True))
    t = {key:escape(value.replace("{version}",build.VERSION)) for key,value in t.items()}
    menu = menu.split("|")
    titles,descriptions = titles.split("|"),descriptions.split("|")
    assert len(menu)==len(titles)==len(descriptions)==7
    e = escape
    base=f"https://github.com/TomaszK00/ApplyRivet/releases/download/v{build.VERSION}/ApplyRivet-{build.VERSION}-"
    css = (ROOT/"docs/index.html").read_text("utf8").split("<style>",1)[1].split("</style>",1)[0]
    # Common styles are inherited from the English page.
    if LANG_CSS not in css:
        css += LANG_CSS
    css += """
.localized .hero{display:block;padding:58px 0 64px;max-width:900px}
.localized h1{font-size:clamp(42px,6vw,76px);max-width:900px;overflow-wrap:anywhere}
.localized .intro{max-width:800px}
.localized nav .links{flex-wrap:wrap}
.localized .grid article{min-width:0}
.localized .btn{display:inline-block;border:0;margin:16px 0 8px;cursor:pointer}
.localized .prompt{background:#edf4f3;border:1px solid #b4ceca;border-radius:12px;padding:18px;overflow-wrap:anywhere;user-select:all}
.localized .prompt select{width:100%;padding:10px;border:1px solid #b4ceca;border-radius:6px;margin-bottom:12px;background:white}
.localized .notice{display:block;min-height:26px;font-size:14px;margin:4px 0 14px}
.localized .visuals{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:18px}
.localized .visuals img{display:block;width:100%;height:auto;border-radius:10px}
.localized .feature-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:20px;margin-top:24px}
.localized .feature-list article{border:1px solid #c3d1ce;border-radius:12px;padding:20px;background:white}
.localized .feature-list h3{font-size:24px;margin:0 0 12px}
.localized .feature-list p{margin-bottom:12px}
.localized .feature-list a{color:var(--teal);font-weight:bold}
@media(max-width:700px){.localized .visuals{grid-template-columns:1fr}.localized .hero{padding:34px 0 46px}}
"""
    features="".join(f'<article><h3>{e(title)}</h3><p>{e(desc)}</p><a href="{"calculator.html" if ident=="compare" else "index.html#"+ident}" >{OPEN_LABELS[lang]} →</a></article>' for ident,title,desc in zip(FEATURE_IDS,titles,descriptions))
    menu_names=MENUS[lang].split("|")
    assert len(menu_names)==23
    shortcut_options="".join(f'<option value="{i}">{i}. {e(name)}</option>' for i,name in enumerate(menu_names,1))
    prompts=[t[k] for k in ("guide_prompt","search_prompt","cv_prompt","apply_prompt","interview_prompt","compare_prompt","feedback_prompt")]
    options="".join(f'<option value="{i}">{e(name)}</option>' for i,name in enumerate(menu))
    prompt_nodes="".join(f'<p id="prompt-{i}"'+(' hidden' if i else '')+f'>{prompt}</p>' for i,prompt in enumerate(prompts))
    alt = {"pl":"Przykład","es":"Ejemplo","de":"Beispiel","fr":"Exemple","pt":"Exemplo","it":"Esempio"}[lang]
    images="".join(f'<img src="setup-{i}.png" width="720" height="780" alt="{alt} {i} (EN)" loading="eager">' for i in range(1,4))
    return f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{t["intro"]}">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src 'self' data: {COUNTER_URL}; base-uri 'none'; form-action 'none'">
<title>ApplyRivet – {t["quick_title"]}</title>
<style>{css}</style></head>
<body class="localized">
<header><div class="wrap"><nav><a class="brand" href="index.html">ApplyRivet</a><div class="links"><a href="#install">{t["setup"]}</a><a href="#start">{t["start"]}</a><a href="#features">{t["features"]}</a><a class="nav-repo" href="https://github.com/TomaszK00/ApplyRivet">GitHub</a><a class="nav-sponsor" href="{SPONSOR_URL}" rel="noreferrer">♡ {SPONSOR_NAV[lang]}</a></div></nav>
{language_nav(lang)}<div class="hero"><div class="label">ApplyRivet / v{build.VERSION}</div><h1>{t["headline"]}</h1><p class="intro">{t["intro"]}</p><div class="cta"><a class="primary" href="#install">{t["setup"]} ↓</a><a href="#start">{t["start"]} →</a></div></div></div></header>
<main><section id="install"><div class="wrap"><h2>{t["quick_title"]}</h2><p>{t["quick_intro"]}</p>
<div class="grid"><article><h3>{t["download"]}</h3><a href="{base}standalone.md">{t["download"]} ↓</a><p>{t["attach"]}</p></article>
<article><h3>{t["install_title"]}</h3><a href="{base}modular.zip">{t["modular"]} ↓</a><p>{t["install_text"]}</p></article>
<article><h3>{t["next"]}</h3><p class="prompt" id="first">{e(first)}</p><button type="button" class="btn primary" id="copyFirst">{t["copy"]}</button><span class="notice" role="status" id="firstNotice"></span></article></div>
<h3>{t["check"]}</h3><p>{t["checks"]}</p><p class="note">{t["images"]}</p><div class="visuals">{images}</div>
<p class="note"><a href="{base}templates.zip">{t["templates"]}</a> · <a href="{base}standalone.zip">{t["optional_zip"]}</a></p></div></section>
<section id="start"><div class="wrap"><h2>{t["evidence"]}</h2><p>{t["choose_task"]}</p><div class="prompt"><label for="task">{t["start"]}</label><select id="task">{options}</select><div id="messages" aria-live="polite">{prompt_nodes}</div><button type="button" class="btn primary" id="copyTask">{t["use_prompt"]}</button><span role="status" class="notice" id="taskNotice"></span></div><details open><summary>{MENU_LABELS[lang]}</summary><div class="prompt"><select id="shortcut" aria-label="{MENU_LABELS[lang]}">{shortcut_options}</select><button class="btn primary" type="button" id="copyShortcut">{t["use_prompt"]}</button><span class="notice" role="status" id="shortcutNotice"></span></div></details></div></section>
<section id="features"><div class="wrap"><h2>{t["features"]}</h2><p>{t["english_note"]}</p><div class="feature-list">{features}</div></div></section>
<section><div class="wrap"><h2>{t["privacy_title"]}</h2><p>{t["privacy"]}</p><p>{t["licence"]} <a href="https://github.com/TomaszK00/ApplyRivet/blob/main/LICENSE">LICENSE</a> · <a href="https://github.com/TomaszK00/ApplyRivet/discussions">GitHub Discussions</a></p></div></section>{sponsor_markup(lang)}</main>
<footer><div class="wrap"><strong>ApplyRivet {build.VERSION}</strong><div class="links"><a href="https://github.com/TomaszK00/ApplyRivet/discussions">{t["discussion"]}</a><a href="https://github.com/TomaszK00/ApplyRivet">{t["github"]}</a><a href="{SPONSOR_URL}" rel="noreferrer">{SPONSOR_NAV[lang]}</a></div>{counter_markup(lang)}</div></footer>
<script>
(()=>{{const get=id=>document.getElementById(id),task=get('task'),messages=[...get('messages').children];
function show(){{messages.forEach((p,i)=>p.hidden=i!==Number(task.value));get('taskNotice').textContent='';}}
task.addEventListener('change',show);
async function copy(text,notice){{try{{await navigator.clipboard.writeText(text);notice.textContent={js(raw.splitlines()[12])};}}catch{{notice.textContent={js(raw.splitlines()[13])};}}}}
get('copyFirst').addEventListener('click',()=>copy(get('first').textContent,get('firstNotice')));
get('copyTask').addEventListener('click',()=>copy(messages[Number(task.value)].textContent,get('taskNotice')));
get('copyShortcut').addEventListener('click',()=>copy(get('shortcut').value,get('shortcutNotice')));
show();}})();
</script></body></html>
'''

def js(value):
    import json
    return json.dumps(value,ensure_ascii=False)

def generate():
    for lang in DATA:
        (ROOT/"docs"/(lang+".html")).write_text(render(lang),encoding="utf8")

if __name__=="__main__":
    generate()
