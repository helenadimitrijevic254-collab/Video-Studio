# Drehbuch: Lernvideo TF 12.9 – Unternehmensgründung, rechtliche Rahmenbedingungen, Rechtsformen
# Jede Szene: Teil, Titel, Kann-Codes, Layout und Beats (gesprochener Text, Bildschirm-Element).

def card(icon, h, p="", cls=""):
    return f'<div class="card {cls}"><div class="ic">{icon}</div><div><h4>{h}</h4><p>{p}</p></div></div>'

def row(label, text, cls=""):
    return f'<div class="row {cls}"><b>{label}</b><span>{text}</span></div>'

def tr(*cells, cls=""):
    return f'<div class="tr {cls}">' + "".join(f"<div>{c}</div>" for c in cells) + "</div>"

def calc(*lines):
    return '<div class="calc">' + "".join(f"<div>{l}</div>" for l in lines) + "</div>"

def merke(text):
    return f'<div class="merke"><b>Merke:</b> {text}</div>'

def cover(icon, big, small):
    return f'<div class="cover"><div class="cic">{icon}</div><h1>{big}</h1><p>{small}</p></div>'


SZENEN = [
# ---------------------------------------------------------------- INTRO
dict(teil="", titel="", codes="", layout="center", beats=[
 ("Hallo Helena. Morgen schreibst du deine Klausur, und heute gehen wir alles noch einmal ganz in Ruhe zusammen durch.",
  cover("📚", "Unternehmensgründung &amp; Rechtsformen", "Dein Lernvideo zur Kann-Liste TF 12.9")),
 ("Wir folgen genau deiner Kann-Liste. Teil A: die Voraussetzungen für eine Gründung. Teil B: die rechtlichen Rahmenbedingungen. Und Teil C: die Rechtsformen, also das Herzstück der Klausur.",
  '<div class="chips3"><span>A · Gründung</span><span>B · Recht</span><span>C · Rechtsformen</span></div>'),
 ("Ein kleiner Tipp: Wenn ein Thema für dich neu ist, halte das Video kurz an und erklär es laut mit eigenen Worten. So bleibt es am besten hängen. Los geht's.",
  None),
]),

# ---------------------------------------------------------------- TEIL A
dict(teil="A", titel="", codes="", layout="center", beats=[
 ("Teil A. Bevor es ein Unternehmen gibt, braucht es Ziele, eine gute Idee, die richtigen Menschen, genug Geld und einen passenden Ort.",
  cover("💡", "Teil A", "Voraussetzungen für eine Unternehmensgründung")),
]),

dict(teil="A", titel="Unternehmensziele", codes="A1 ★ · A2", layout="cards c3", beats=[
 ("Jedes Unternehmen verfolgt Ziele, und die teilen wir in drei Gruppen.",
  None),
 ("Ökonomische Ziele drehen sich ums Geld: Gewinn, Umsatz oder Marktanteil steigern.",
  card("💶", "Ökonomisch", "Gewinn, Umsatz, Marktanteil")),
 ("Ökologische Ziele schützen die Umwelt: zum Beispiel weniger CO2, weniger Verpackung, mehr regionale Zutaten.",
  card("🌿", "Ökologisch", "weniger CO₂, Abfall, Energie")),
 ("Und soziale Ziele betreffen die Menschen: faire Löhne, sichere Arbeitsplätze, gute Arbeitsbedingungen.",
  card("🤝", "Sozial", "faire Löhne, sichere Jobs")),
 ("Wichtig für die Klausur: Ein Ziel muss messbar formuliert sein. Also mit Inhalt, Ausmaß und Zeitbezug. Zum Beispiel: Wir steigern unseren Umsatz bis Ende 2027 um zehn Prozent.",
  '<div class="wide quote">„Wir steigern den <u>Umsatz</u> bis <u>Ende 2027</u> um <u>10 %</u>.“<small>Inhalt · Zeitbezug · Ausmaß</small></div>'),
 ("Ziele können sich auch gegenseitig beeinflussen. Bei Zielharmonie fördert ein Ziel das andere, etwa Energie sparen und Kosten senken. Beim Zielkonflikt behindert eines das andere, zum Beispiel teure Bio-Zutaten und gleichzeitig Kosten senken. Und bei Zielneutralität haben sie gar nichts miteinander zu tun.",
  '<div class="wide trio"><span class="g">Harmonie ↗↗</span><span class="r">Konflikt ↗↘</span><span class="n">Neutralität ↗ –</span></div>'),
]),

dict(teil="A", titel="Geschäftsidee und Gründerperson", codes="A3 · A4 · A5", layout="cards c3", beats=[
 ("Eine Geschäftsidee ist tragfähig, wenn sie einen echten Kundennutzen hat, sich von der Konkurrenz abhebt, genug Nachfrage findet und sich finanzieren lässt. Denk an Vegari: Fleischalternativen treffen einen wachsenden Markt. Das ist eine Chance. Ein Risiko wäre, dass große Konkurrenten nachziehen.",
  card("🎯", "Tragfähige Idee", "Kundennutzen, Alleinstellung, Nachfrage, finanzierbar")),
 ("Dann die Person dahinter. Eine Gründerin braucht Fachwissen, kaufmännische Kenntnisse, Belastbarkeit, Mut zum Risiko und Durchsetzungsvermögen.",
  card("🧑‍💼", "Persönlich", "Fachwissen, kaufm. Wissen, Belastbarkeit, Risikobereitschaft")),
 ("Und das Finanzielle: Eigenkapital, eine gute Kreditwürdigkeit bei der Bank, und Fördermittel, zum Beispiel von der KfW oder den Gründungszuschuss.",
  card("🏦", "Finanziell", "Eigenkapital, Kreditwürdigkeit, Fördermittel")),
 ("Merk dir: Ohne Eigenkapital gibt die Bank kaum einen Kredit, denn das Eigenkapital zeigt, dass die Gründerin selbst ins Risiko geht.",
  merke("Eigenkapital ist die Eintrittskarte für den Kredit.")),
]),

dict(teil="A", titel="Kapitalbedarf berechnen", codes="A6", layout="tbl", head=("Position", "Beispiel"), beats=[
 ("Wie viel Geld braucht eine Gründung? Dafür addieren wir einfach alles, was vor den ersten Einnahmen bezahlt werden muss.",
  None),
 ("Zuerst das Anlagevermögen, also alles, was lange bleibt: Maschinen und Ausstattung.",
  tr("Anlagevermögen (Maschinen, Ausstattung)", "50.000 €")),
 ("Dann das Umlaufvermögen: Material und Waren.",
  tr("Umlaufvermögen (Material, Waren)", "8.000 €")),
 ("Ganz wichtig und oft vergessen: die laufenden Kosten, bis die Einnahmen fließen. Miete, Löhne, Versicherungen. Sagen wir drei Monate mal fünftausend Euro.",
  tr("Laufende Kosten (3 Monate × 5.000 €)", "15.000 €")),
 ("Dazu die Gründungskosten, wie Notar und Anmeldung.",
  tr("Gründungskosten (Notar, Anmeldung)", "2.000 €")),
 ("Zusammen ergibt das einen Kapitalbedarf von fünfundsiebzigtausend Euro.",
  tr("<b>Kapitalbedarf</b>", "<b>75.000 €</b>", cls="sum")),
 ("Und warum ist das so wichtig? Bei Überfinanzierung liegt Geld ungenutzt herum und kostet Zinsen. Bei Unterfinanzierung geht dem Unternehmen das Geld aus. Es wird zahlungsunfähig, und im schlimmsten Fall droht die Insolvenz.",
  '<div class="wide duo"><span class="g">Über: unnötige Zinsen</span><span class="r">Unter: Zahlungsunfähigkeit → Insolvenz</span></div>'),
]),

dict(teil="A", titel="Standortfaktoren", codes="A7 ★ · A8 ★", layout="cards c3", beats=[
 ("Der Standort kam in den Prüfungen besonders oft vor. Standortfaktoren ordnest du drei Bereichen zu.",
  None),
 ("Ökonomisch: Nähe zu den Kunden, Arbeitskräfte, Verkehrsanbindung, Mieten, die Höhe der Gewerbesteuer und die Konkurrenz vor Ort.",
  card("📈", "Ökonomisch", "Kundennähe, Arbeitskräfte, Verkehr, Miete, Gewerbesteuer")),
 ("Ökologisch: Umweltauflagen, Lärmschutz und die Frage, ob Rohstoffe aus der Region kommen.",
  card("🌳", "Ökologisch", "Umweltauflagen, Lärmschutz, regionale Rohstoffe")),
 ("Politisch: Förderprogramme, Subventionen und Rechtssicherheit.",
  card("🏛️", "Politisch", "Fördermittel, Subventionen, Rechtssicherheit")),
 ("Im Fall gehst du so vor: Du suchst die Faktoren im Text, prüfst, ob sie für oder gegen den Standort sprechen, und urteilst zum Schluss. Bei der Wettbewerbssituation gilt: Viele Konkurrenten bedeuten Druck auf die Preise, können aber auch viel Laufkundschaft anlocken.",
  merke("Faktor aus dem Fall → passt er? → begründetes Urteil.")),
]),

dict(teil="A", titel="Der Businessplan", codes="A9", layout="cards c4", beats=[
 ("Der Businessplan ist das schriftliche Konzept einer Gründung. Er beschreibt die Idee und plant die ersten drei bis fünf Jahre.",
  None),
 ("Seine Bestandteile: eine Zusammenfassung, die Geschäftsidee und die Gründerperson.",
  card("📝", "Idee &amp; Gründer", "Zusammenfassung, Geschäftsidee, Person")),
 ("Dann Markt und Wettbewerb, also Zielgruppe und Konkurrenz, und das Marketing.",
  card("🔍", "Markt &amp; Marketing", "Zielgruppe, Konkurrenz, 4 P")),
 ("Außerdem Rechtsform und Organisation.",
  card("⚖️", "Rechtsform", "Organisation, Personal")),
 ("Und ganz entscheidend: der Finanzplan mit Kapitalbedarf, Finanzierung und Rentabilität, dazu Chancen und Risiken.",
  card("📊", "Finanzplan", "Kapitalbedarf, Finanzierung, Chancen &amp; Risiken")),
 ("Warum braucht man ihn? Die Bank prüft damit, ob sie einen Kredit vergibt. Ohne überzeugenden Businessplan gibt es meistens kein Geld. Und die Gründerin selbst zwingt er, alles einmal gründlich durchzudenken.",
  merke("Businessplan = Grundlage für die Kreditentscheidung der Bank.")),
]),

# ---------------------------------------------------------------- TEIL B
dict(teil="B", titel="", codes="", layout="center", beats=[
 ("Teil B. Jetzt wird es rechtlich: Wer ist eigentlich Kaufmann, wie darf ein Unternehmen heißen, und wofür gibt es das Handelsregister?",
  cover("§", "Teil B", "Rechtliche Rahmenbedingungen")),
]),

dict(teil="B", titel="Gewerbe und Kaufmann", codes="B1 · B2 ★ · B3 ★ · B4", layout="rows", beats=[
 ("Ein Gewerbe ist jede selbstständige, auf Dauer angelegte, erlaubte Tätigkeit mit Gewinnabsicht. Keine Gewerbe sind freie Berufe, wie Ärzte und Anwälte, und die Landwirtschaft.",
  row("Gewerbe", "selbstständig · auf Dauer · erlaubt · mit Gewinnabsicht")),
 ("Ein Handelsgewerbe ist ein Gewerbe, das so groß ist, dass es einen kaufmännisch eingerichteten Geschäftsbetrieb braucht. Erkennbar an hohem Umsatz, vielen Mitarbeitern, vielen Kunden und Lieferanten.",
  row("Handelsgewerbe", "Gewerbe, das einen kaufmännischen Geschäftsbetrieb erfordert")),
 ("Und dann die drei Kaufmannsarten. Der Istkaufmann betreibt ein Handelsgewerbe und ist automatisch Kaufmann. Die Eintragung ins Handelsregister ist Pflicht, bestätigt aber nur, was schon gilt.",
  row("Istkaufmann", "§ 1 HGB · Handelsgewerbe → automatisch Kaufmann", "c1")),
 ("Der Kannkaufmann ist zum Beispiel ein Kleingewerbetreibender, der sich freiwillig eintragen lässt. Erst durch die Eintragung wird er Kaufmann.",
  row("Kannkaufmann", "§ 2, § 3 HGB · Kleingewerbe, Land- und Forstwirtschaft · erst durch Eintragung", "c2")),
 ("Und der Formkaufmann ist Kaufmann allein wegen seiner Rechtsform: GmbH, UG und AG.",
  row("Formkaufmann", "§ 6 HGB · GmbH, UG, AG · kraft Rechtsform", "c3")),
 ("Was folgt daraus? Für Kaufleute gilt das HGB. Sie müssen Bücher führen, führen eine Firma, stehen im Handelsregister, können Prokura erteilen und müssen mangelhafte Ware sofort rügen.",
  merke("Kaufmann → HGB gilt: Buchführung, Firma, Handelsregister, Prokura, sofortige Rüge.")),
]),

dict(teil="B", titel="Die Firma", codes="B5 ★ · B6 ★", layout="cards c4", beats=[
 ("Achtung, Falle! Im Alltag sagen wir Firma zum Unternehmen. Rechtlich ist die Firma aber nur der Name, unter dem ein Kaufmann seine Geschäfte betreibt und unterschreibt. Paragraf siebzehn HGB.",
  '<div class="wide quote">Firma = der <u>Name</u> des Kaufmanns<small>§ 17 HGB</small></div>'),
 ("Es gibt vier Firmenarten. Die Personenfirma enthält einen Namen, etwa Peter Paulus e. K.",
  card("👤", "Personenfirma", "Peter Paulus e. K.")),
 ("Die Sachfirma beschreibt, was das Unternehmen macht, etwa Feuerschalen e. K.",
  card("🔥", "Sachfirma", "Feuerschalen e. K.")),
 ("Die Fantasiefirma ist ein ausgedachter Name, wie Burnado e. K. oder Vegari KG. Und die Mischfirma kombiniert diese Arten.",
  card("✨", "Fantasie- / Mischfirma", "Burnado e. K. · Vegari KG")),
 ("Ganz wichtig: Der Rechtsformzusatz muss immer dabei sein. Also e. K., OHG, KG, GmbH oder UG haftungsbeschränkt.",
  card("🏷️", "Rechtsformzusatz", "immer Pflicht!")),
 ("Die Firmengrundsätze: Wahrheit und Klarheit, die Firma darf nicht täuschen. Ausschließlichkeit, sie muss sich am Ort von anderen unterscheiden. Beständigkeit, sie darf beim Inhaberwechsel bleiben. Öffentlichkeit, sie wird ins Handelsregister eingetragen. Und Einheit, ein Unternehmen hat nur eine Firma.",
  merke("Wahrheit · Ausschließlichkeit · Beständigkeit · Öffentlichkeit · Einheit")),
]),

dict(teil="B", titel="Das Handelsregister", codes="B7 ★ · B8 ★", layout="cards c2", beats=[
 ("Das Handelsregister ist ein öffentliches, elektronisches Verzeichnis beim Amtsgericht. Jeder darf hineinschauen.",
  None),
 ("Es hat zwei Abteilungen. In Abteilung A stehen die Einzelkaufleute und die Personengesellschaften, also OHG und KG.",
  card("🅰️", "Abteilung A", "e. K., OHG, KG")),
 ("In Abteilung B stehen die Kapitalgesellschaften, also GmbH, UG und AG.",
  card("🅱️", "Abteilung B", "GmbH, UG, AG")),
 ("Aus einem Auszug kannst du ablesen: Firma, Sitz, Gegenstand des Unternehmens, Inhaber oder Geschäftsführer, das Stammkapital, Prokuristen und bei der KG die Haftsumme der Kommanditisten.",
  '<div class="wide quote small">Auszug: Firma · Sitz · Gegenstand · Inhaber/Geschäftsführer · Stammkapital · Prokura · Haftsumme</div>'),
 ("Jetzt das Wichtigste: die Wirkung. Deklaratorisch heißt rechtsbezeugend. Die Rechtslage besteht schon, die Eintragung bestätigt sie nur. So ist es beim Istkaufmann und bei der Prokura.",
  card("📣", "deklaratorisch", "bestätigt nur · Istkaufmann, Prokura", "g")),
 ("Konstitutiv heißt rechtserzeugend. Erst die Eintragung schafft die Rechtslage. So beim Kannkaufmann, bei der GmbH und bei der UG.",
  card("🔨", "konstitutiv", "erzeugt erst · Kannkaufmann, GmbH, UG", "r")),
 ("Und der öffentliche Glaube, Paragraf fünfzehn HGB: Dritte dürfen sich auf das Register verlassen. Wurde zum Beispiel einer Prokuristin die Prokura entzogen, das aber nicht eingetragen, dann ist das Unternehmen an ihre Geschäfte weiterhin gebunden.",
  merke("Was nicht eingetragen ist, kann man gutgläubigen Dritten nicht entgegenhalten.")),
]),

dict(teil="B", titel="Anmeldung und Schutz der Idee", codes="B9 · B10", layout="cards c4", beats=[
 ("Bei der Gründung meldest du dich zuerst beim Gewerbeamt an. Das informiert automatisch das Finanzamt, die IHK oder Handwerkskammer und die Berufsgenossenschaft. Hast du Mitarbeiter, brauchst du eine Betriebsnummer von der Agentur für Arbeit. Und Kaufleute gehen über den Notar zum Handelsregister.",
  '<div class="wide flow"><span>Gewerbeamt</span>→<span>Finanzamt</span><span>IHK / HWK</span><span>Berufsgenossenschaft</span><span>Agentur für Arbeit</span><span>Notar → Handelsregister</span></div>'),
 ("Und wie schützt man seine Idee? Mit vier Schutzrechten, alle beim Deutschen Patent- und Markenamt. Das Patent schützt eine technische Erfindung. Es wird gründlich geprüft und gilt höchstens zwanzig Jahre.",
  card("⚙️", "Patent", "technische Erfindung · geprüft · max. 20 J.")),
 ("Das Gebrauchsmuster ist das kleine Patent: ungeprüft, schnell und günstig, höchstens zehn Jahre.",
  card("🔧", "Gebrauchsmuster", "„kleines Patent“ · ungeprüft · max. 10 J.")),
 ("Die Marke schützt Namen und Logos. Sie gilt zehn Jahre und lässt sich beliebig oft verlängern.",
  card("™️", "Marke", "Name, Logo · 10 J., immer verlängerbar")),
 ("Und das Design schützt das Aussehen, also Form und Farbe, bis zu fünfundzwanzig Jahre.",
  card("🎨", "Design", "Form &amp; Farbe · max. 25 J.")),
]),

# ---------------------------------------------------------------- TEIL C
dict(teil="C", titel="", codes="", layout="center", beats=[
 ("Teil C, die Rechtsformen. Hier liegen die meisten Punkte der Klausur, also bleib dran.",
  cover("🏢", "Teil C", "Rechtsformen")),
 ("Es gibt drei Familien. Das Einzelunternehmen, die Personengesellschaften OHG und KG, bei denen Menschen persönlich haften, und die Kapitalgesellschaften GmbH und UG. Die sind eine juristische Person und haften nur mit ihrem Gesellschaftsvermögen.",
  '<div class="chips3"><span>Einzelunternehmen<br><small>e. K.</small></span><span>Personengesellschaften<br><small>OHG · KG</small></span><span>Kapitalgesellschaften<br><small>GmbH · UG</small></span></div>'),
]),

dict(teil="C", titel="Das Einzelunternehmen", codes="C1 ★ · C2", layout="cards c2", beats=[
 ("Beim Einzelunternehmen, dem eingetragenen Kaufmann, gehört alles einer Person. Wie bei Peter Paulus mit seinem Burnado e. K.",
  None),
 ("Die Vorteile: Er entscheidet allein und schnell, der Gewinn gehört ihm allein, und es gibt kein Mindestkapital.",
  card("👍", "Vorteile", "alleinige Entscheidung · ganzer Gewinn · kein Mindestkapital", "g")),
 ("Die Nachteile: Er haftet unbeschränkt, also auch mit seinem Privatvermögen. Er trägt das Risiko allein, hat nur begrenzt Kapital und die ganze Arbeitslast.",
  card("👎", "Nachteile", "unbeschränkte Haftung · Risiko &amp; Arbeit allein · wenig Kapital", "r")),
 ("Gründung: Gewerbe anmelden, und bei einem Handelsgewerbe über den Notar ins Handelsregister, Abteilung A. Vertreten darf das Unternehmen der Inhaber allein, oder jemand, dem er Prokura oder Handlungsvollmacht erteilt hat.",
  merke("Gründung: Gewerbeamt + Handelsregister A · Vertretung: Inhaber (oder Prokurist)")),
]),

dict(teil="C", titel="Die OHG – Gründung, Führung, Haftung", codes="C3 ★ · C4 ★", layout="rows", beats=[
 ("Die offene Handelsgesellschaft. Für die Gründung brauchst du mindestens zwei Gesellschafter und ein Handelsgewerbe. Der Gesellschaftsvertrag ist formfrei, und ein Mindestkapital gibt es nicht.",
  row("Gründung", "mind. 2 Gesellschafter · formfreier Vertrag · kein Mindestkapital · HR Abt. A")),
 ("Geschäftsführung ist das Innenverhältnis. Jeder Gesellschafter darf gewöhnliche Geschäfte allein erledigen. Für außergewöhnliche Geschäfte, etwa ein Grundstück kaufen, müssen alle zustimmen.",
  row("Geschäftsführung", "innen · jeder allein bei gewöhnlichen Geschäften · außergewöhnlich: alle")),
 ("Vertretung ist das Außenverhältnis. Jeder Gesellschafter vertritt die OHG allein, und das kann gegenüber Dritten nicht beschränkt werden. Kauft einer also gegen eine interne Absprache ein, ist der Vertrag trotzdem wirksam. Intern muss er aber eventuell Schadenersatz leisten.",
  row("Vertretung", "außen · jeder allein · nach außen nicht beschränkbar")),
 ("Und die Haftung, das kommt garantiert dran. Die Gesellschafter haften unbeschränkt, also mit dem Privatvermögen. Unmittelbar, der Gläubiger kann direkt zu ihnen gehen. Und gesamtschuldnerisch, jeder haftet für die gesamte Schuld.",
  row("Haftung", "unbeschränkt · unmittelbar · gesamtschuldnerisch (solidarisch)", "c3")),
 ("Merk dir dazu: Wer neu eintritt, haftet auch für alte Schulden. Und wer austritt, haftet noch fünf Jahre lang nach.",
  merke("Neuer Gesellschafter haftet für Altschulden · Nachhaftung beim Austritt: 5 Jahre.")),
]),

dict(teil="C", titel="Die OHG – Gewinnverteilung", codes="C5 ★", layout="calc", beats=[
 ("Seit 2024 verteilt das Gesetz den Gewinn nach den Beteiligungsverhältnissen, also im Verhältnis der Einlagen. Oft regelt aber der Gesellschaftsvertrag etwas anderes, wie bei der Starfood OHG aus deiner Probeklausur.",
  '<div class="wide quote small">Gesetz (seit 2024): nach Beteiligung, also im Verhältnis der Einlagen · Vertrag kann abweichen</div>'),
 ("Gewinn: 468.000 Euro. Laut Vertrag bekommt jeder zuerst vier Prozent Zinsen auf seine Einlage ausgezahlt.",
  calc("Martin 600.000 € × 4 % = <b>24.000 €</b>", "Lukas 350.000 € × 4 % = <b>14.000 €</b>", "Mehmet 250.000 € × 4 % = <b>10.000 €</b>")),
 ("Das sind zusammen 48.000 Euro. Es bleiben 420.000 Euro, und die werden nach Köpfen verteilt, also durch drei. Jeder bekommt 140.000 Euro, aber dieser Teil bleibt im Unternehmen.",
  calc("468.000 € − 48.000 € = 420.000 €", "420.000 € ÷ 3 = <b>140.000 € je Kopf</b>")),
 ("Martins neue Kapitaleinlage: alte Einlage plus Gewinnanteil minus Privatentnahmen. 600.000 plus 140.000 minus 60.000 ergibt 680.000 Euro. Die Zinsen zählen hier nicht mit, weil sie ja ausgezahlt wurden.",
  calc("600.000 € + 140.000 € − 60.000 € = <b class='res'>680.000 €</b>")),
]),

dict(teil="C", titel="Die KG – zwei Rollen", codes="C6 ★ · C7", layout="cards c2", beats=[
 ("Die Kommanditgesellschaft hat zwei Arten von Gesellschaftern.",
  None),
 ("Der Komplementär ist der Vollhafter. Er haftet unbeschränkt, führt die Geschäfte und vertritt die KG nach außen.",
  card("🧑‍✈️", "Komplementär", "haftet unbeschränkt · führt &amp; vertritt")),
 ("Der Kommanditist ist der Teilhafter. Er haftet nur bis zu seiner im Handelsregister eingetragenen Haftsumme. Er führt keine Geschäfte, kann aber außergewöhnlichen Geschäften widersprechen und den Jahresabschluss prüfen.",
  card("💼", "Kommanditist", "haftet bis zur Haftsumme · keine Geschäftsführung · Kontrollrecht")),
 ("Die Vorteile, wie bei Keramoji: Der Komplementär bekommt Kapital, ohne Macht abzugeben. Die Kommanditistinnen bekommen Gewinn, ohne mitarbeiten zu müssen, und riskieren nur ihre Einlage.",
  '<div class="wide duo"><span class="g">Komplementär: Kapital ohne Machtverlust</span><span class="g">Kommanditist: Rendite, begrenztes Risiko</span></div>'),
 ("Und jetzt die Falle aus der Seeberg-Aufgabe. Fängt die KG schon vor der Eintragung an zu arbeiten, haften die Kommanditisten, die zugestimmt haben, für diese Zeit unbeschränkt. Erst die Eintragung der Haftsumme schützt sie, weil Gläubiger dann sehen können, wie weit die Haftung reicht. Und: Ein Kommanditist darf die KG nicht vertreten. Schließt er allein ein Geschäft ab, ist die KG nicht daran gebunden, außer er hat Prokura.",
  merke("Vor Eintragung haftet der Kommanditist unbeschränkt (§ 176 HGB). Kommanditist ohne Prokura bindet die KG nicht.")),
]),

dict(teil="C", titel="Die KG – Gewinnverteilung", codes="C8 ★", layout="calc", beats=[
 ("Rechnen wir die Keramoji KG. Gewinn: 66.000 Euro. Samuel bekommt vorab zehn Prozent für die Geschäftsführung.",
  calc("66.000 € × 10 % = <b>6.600 € vorab für Samuel</b>")),
 ("Es bleiben 59.400 Euro. Samuel soll doppelt so viel bekommen wie beide Schwestern zusammen. Das sind also drei Teile: zwei für Samuel, einer für die Schwestern.",
  calc("66.000 € − 6.600 € = 59.400 €", "59.400 € ÷ 3 Teile = <b>19.800 € je Teil</b>")),
 ("Samuel bekommt also 6.600 plus 39.600, das sind 46.200 Euro. Clara und Luisa teilen sich 19.800 Euro, also je 9.900 Euro. Probe: Zusammen sind das wieder 66.000 Euro.",
  calc("Samuel: 6.600 € + 39.600 € = <b class='res'>46.200 €</b>", "Clara und Luisa: je <b class='res'>9.900 €</b>", "<span class='ok'>Probe: 46.200 + 9.900 + 9.900 = 66.000 € ✓</span>")),
 ("Kleiner Trick der Aufgabe: Die Einlagen standen zwar im Text, spielten aber gar keine Rolle. Lies immer genau, was der Vertrag sagt.",
  merke("Nicht jede Zahl im Text wird gebraucht. Der Vertrag bestimmt den Rechenweg.")),
]),

dict(teil="C", titel="Die GmbH – Gründung und Organe", codes="C9 ★ · C10", layout="rows", beats=[
 ("Die GmbH ist eine juristische Person, also selbst Trägerin von Rechten und Pflichten. Gründen kann sie schon eine Person. Der Gesellschaftsvertrag muss notariell beurkundet werden, und das Stammkapital beträgt mindestens 25.000 Euro, von denen mindestens die Hälfte eingezahlt sein muss.",
  row("Gründung", "ab 1 Person · Notar · Stammkapital mind. 25.000 € (mind. 12.500 € eingezahlt)")),
 ("Die Eintragung in Abteilung B ist konstitutiv. Erst dann gibt es die GmbH. Wer vorher schon im Namen der Gesellschaft handelt, haftet persönlich.",
  row("Eintragung", "HR Abt. B · konstitutiv · vorher haften die Handelnden persönlich")),
 ("Die Organe: Der Geschäftsführer leitet und vertritt die GmbH.",
  row("Geschäftsführer", "leitet und vertritt", "c1")),
 ("Die Gesellschafterversammlung ist das oberste Organ. Sie stellt den Jahresabschluss fest, entscheidet über den Gewinn, bestellt und entlässt den Geschäftsführer und darf ihm Weisungen geben. Abgestimmt wird nach Geschäftsanteilen: ein Euro, eine Stimme. Ein Aufsichtsrat ist erst ab 500 Mitarbeitern Pflicht.",
  row("Gesellschafterversammlung", "oberstes Organ · Weisungen · Gewinnverwendung · 1 € = 1 Stimme", "c2")),
 ("Bei den Rasurrebellen hat Thore vierzig Prozent, Mika fünfundzwanzig und Pelle fünfunddreißig. Allein hat keiner von beiden Macht, aber zusammen haben Mika und Pelle sechzig Prozent. Sie können Thore Weisungen geben oder ihn sogar abberufen.",
  merke("Mika 25 % + Pelle 35 % = 60 % → gemeinsam Mehrheit gegen Thore (40 %).")),
]),

dict(teil="C", titel="Die GmbH – Haftung und Gewinn", codes="C11 · C12 ★", layout="calc", beats=[
 ("Die GmbH haftet nur mit ihrem Gesellschaftsvermögen. Die Gesellschafter riskieren nur ihre Einlage. Aber es gibt Ausnahmen: noch nicht eingezahlte Einlagen, Handeln vor der Eintragung, Pflichtverletzungen des Geschäftsführers, und persönliche Bürgschaften gegenüber der Bank.",
  '<div class="wide quote small">Haftung: nur Gesellschaftsvermögen · Ausnahmen: offene Einlage · vor Eintragung · Pflichtverletzung GF · Bürgschaft</div>'),
 ("Der Gewinn wird nach Geschäftsanteilen verteilt. Rasurrebellen: 278.000 Euro Gewinn, Stammkapital insgesamt drei Millionen.",
  calc("Thore 1.200.000 € = 40 % → <b class='res'>111.200 €</b>", "Mika 750.000 € = 25 % → <b class='res'>69.500 €</b>", "Pelle 1.050.000 € = 35 % → <b class='res'>97.300 €</b>")),
 ("Und wenn eine Ausschüttungsquote vorgegeben ist, zum Beispiel fünfzig Prozent, dann wird nur dieser Teil verteilt, der Rest bleibt als Rücklage im Unternehmen. Thore bekäme dann 55.600 Euro.",
  calc("Ausschüttungsquote 50 %: 278.000 € × 50 % = 139.000 €", "Thore: 139.000 € × 40 % = <b>55.600 €</b>")),
]),

dict(teil="C", titel="Die UG (haftungsbeschränkt)", codes="C13 · C14 ★", layout="calc", beats=[
 ("Die UG ist die Mini-GmbH. Sie kann schon mit einem Euro Stammkapital gegründet werden und haftet trotzdem nur mit dem Gesellschaftsvermögen. Mit dem Musterprotokoll ist die Gründung günstig, und später kann sie zur GmbH werden. Der Nachteil: Banken sehen sie oft als weniger kreditwürdig.",
  '<div class="wide quote small">ab 1 € · Haftung beschränkt · günstige Gründung · später GmbH möglich · Nachteil: geringere Kreditwürdigkeit</div>'),
 ("Und ihre Besonderheit: Ein Viertel des Jahresüberschusses muss in die gesetzliche Rücklage, so lange, bis 25.000 Euro Stammkapital erreicht sind. Bei der Humbebrause UG mit 13.200 Euro Gewinn sind das 3.300 Euro Rücklage.",
  calc("13.200 € × 25 % = <b>3.300 € Rücklage</b>", "13.200 € − 3.300 € = 9.900 € zur Verteilung")),
 ("Die 9.900 Euro werden nach Anteilen verteilt. Das Stammkapital beträgt 15.000 Euro. Frau Kraft hat die Hälfte, Herr Wilhelm fünfunddreißig Prozent, Herr Sauer fünfzehn Prozent.",
  calc("Frau Kraft 50 % → <b class='res'>4.950 €</b>", "Herr Wilhelm 35 % → <b class='res'>3.465 €</b>", "Herr Sauer 15 % → <b class='res'>1.485 €</b>")),
]),

dict(teil="C", titel="Rechtsformwahl und Rechtsformwechsel", codes="C15 ★ · C16", layout="tbl", head=("Kriterium", "e. K.", "OHG", "KG", "GmbH / UG"), cols=5, beats=[
 ("Zum Schluss das Vergleichen. Die wichtigsten Kriterien sind Haftung, Leitung, Kapital und Gründungsaufwand.",
  None),
 ("Die Haftung.",
  tr("Haftung", "unbeschränkt", "alle unbeschränkt", "Kompl. voll, Komm. bis Haftsumme", "nur Gesellschafts&shy;vermögen")),
 ("Wer leitet.",
  tr("Leitung", "Inhaber allein", "alle Gesellschafter", "nur Komplementär", "Geschäftsführer")),
 ("Und das Kapital.",
  tr("Mindestkapital", "keins", "keins", "keins", "25.000 € / ab 1 €")),
 ("Gründe für einen Wechsel sind neue Gesellschafter und mehr Kapital, eine Haftung, die man begrenzen will, oder Wachstum. Peter Paulus könnte zum Beispiel eine KG gründen: Er bleibt als Komplementär der Chef, und sein Bekannter steigt als Kommanditist ein. Und Frau Diehl braucht für den Wechsel von der UG zur GmbH 25.000 Euro Stammkapital, das kann sie aus ihren Rücklagen aufbauen.",
  '<div class="wide duo"><span>Burnado e. K. → KG: Kapital + Kontrolle</span><span>Diehl UG → GmbH: 25.000 € nötig</span></div>'),
 ("Und bei Aufgaben mit beurteilen, diskutieren oder bewerten gilt immer derselbe Aufbau: Pro, Contra, und dann dein eigenes Urteil mit Bezug zum Fall.",
  merke("Beurteilen = Pro + Contra + eigenes Urteil mit Fallbezug.")),
]),

# ---------------------------------------------------------------- OUTRO
dict(teil="", titel="", codes="", layout="center", beats=[
 ("Geschafft! Du hast jetzt alle Themen der Kann-Liste einmal gesehen.",
  cover("🎓", "Geschafft!", "Alle Themen der Kann-Liste TF 12.9")),
 ("Denk morgen an die Operatoren. Nennen heißt Stichpunkte. Beschreiben heißt ganze Sätze. Erläutern heißt beschreiben plus Beispiel aus dem Fall. Und berechnen heißt Ansatz, Rechenweg, Ergebnis mit Euro.",
  '<div class="chips3 four"><span>nennen<br><small>Stichpunkte</small></span><span>beschreiben<br><small>ganze Sätze</small></span><span>erläutern<br><small>+ Beispiel</small></span><span>berechnen<br><small>Weg + €</small></span></div>'),
 ("Jetzt bist du dran: Beantworte die Fragen im Chat, und mal danach deine Ampelkreise aus. Du schaffst das. Viel Erfolg morgen, Helena!",
  None),
]),
]
