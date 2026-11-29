"""Neutral public wording. Keep operational limits; never claim a real commission."""
import re
LANGS=['fr','en','it','es','de']

def five(fr,en,it,es,de):return dict(zip(LANGS,[fr,en,it,es,de]))

LEGAL=five(
 'Ce portail présente des interfaces de services citoyens et des contenus éditoriaux. Il n’est rattaché à aucune administration publique. Les demandes restent dans ce navigateur et ne sont transmises à aucun service administratif. Éditeur : José Giovinazzo, entrepreneur individuel, Sapara Digital. Contact : contact@saparadigital.com.',
 'This portal presents citizen-service interfaces and editorial content. It is not affiliated with a public authority. Requests remain in this browser and are not sent to an administrative service. Publisher: José Giovinazzo, sole trader, Sapara Digital. Contact: contact@saparadigital.com.',
 'Questo portale presenta interfacce di servizi al cittadino e contenuti editoriali. Non è collegato a un’amministrazione pubblica. Le richieste restano in questo browser e non vengono inviate a servizi amministrativi. Editore: José Giovinazzo, imprenditore individuale, Sapara Digital. Contatto: contact@saparadigital.com.',
 'Este portal presenta interfaces de servicios ciudadanos y contenido editorial. No está vinculado a una administración pública. Las solicitudes permanecen en este navegador y no se envían a ningún servicio administrativo. Editor: José Giovinazzo, empresario individual, Sapara Digital. Contacto: contact@saparadigital.com.',
 'Dieses Portal zeigt Oberflächen für Bürgerdienste und redaktionelle Inhalte. Es ist keiner öffentlichen Verwaltung angeschlossen. Anfragen bleiben in diesem Browser und werden nicht an eine Behörde übermittelt. Herausgeber: José Giovinazzo, Einzelunternehmer, Sapara Digital. Kontakt: contact@saparadigital.com.')

OVERRIDES={
 'Concept municipal par TheCatsizerLab':five(*(['Valmer-sur-Rive']*5)),
 'Commune fictive · Démonstration TheCatsizerLab':five('Votre ville, en un regard.','Your town at a glance.','La città, in uno sguardo.','Tu ciudad, de un vistazo.','Ihre Stadt auf einen Blick.'),
 'Commune et coordonnées fictives.':five('Les demandes restent dans ce navigateur.','Requests stay in this browser.','Le richieste restano in questo browser.','Las solicitudes permanecen en este navegador.','Anfragen bleiben in diesem Browser.'),
 'Concept indépendant par TheCatsizerLab.':five(*(['Sapara Digital']*5)),
 'Réalisé par TheCatsizerLab':five(*(['Sapara Digital']*5)),
 'Un concept indépendant, pas un site officiel.':five('Informations sur ce portail.','About this portal.','Informazioni sul portale.','Información sobre este portal.','Informationen zu diesem Portal.'),
 'Adresse fictive · aucun accueil réel':five('Coordonnées de présentation · sans accueil public','Illustrative contact details · no public reception','Recapiti illustrativi · nessuno sportello aperto al pubblico','Datos de contacto ilustrativos · sin atención presencial','Illustrative Kontaktdaten · kein öffentlicher Empfang'),
 'Confirmer la simulation':five('Enregistrer la demande','Save request','Salva la richiesta','Guardar solicitud','Anfrage speichern'),
 'DÉMONSTRATION':five('VALMER-SUR-RIVE','VALMER-SUR-RIVE','VALMER-SUR-RIVE','VALMER-SUR-RIVE','VALMER-SUR-RIVE'),
}

PARAGRAPHS={
 'Tous les événements et programmes présentés sont fictifs':five('Retrouvez les informations pratiques de chaque rendez-vous dans sa fiche.','Find practical information for each event on its page.','Le informazioni pratiche di ogni evento sono disponibili nella relativa scheda.','Consulta la información práctica de cada evento en su ficha.','Praktische Informationen finden Sie auf der jeweiligen Veranstaltungsseite.'),
 'Tous les noms et contacts ci-dessous sont fictifs':five('L’annuaire présente les services, associations et commerces. Les adresses .example ne reçoivent aucun message.','The directory presents services, associations and businesses. Addresses ending in .example do not receive messages.','La directory presenta servizi, associazioni e attività. Gli indirizzi .example non ricevono messaggi.','El directorio presenta servicios, asociaciones y comercios. Las direcciones .example no reciben mensajes.','Das Verzeichnis stellt Dienste, Vereine und Geschäfte vor. Adressen mit der Endung .example empfangen keine Nachrichten.'),
 'Les enseignes de l’annuaire sont fictives':five('Retrouvez les enseignes et leurs informations pratiques dans l’annuaire. Aucun paiement n’est proposé sur ce portail.','Find businesses and practical information in the directory. This portal does not process payments.','Trova le attività e le informazioni pratiche nella directory. Il portale non effettua pagamenti.','Encuentra los comercios y su información práctica en el directorio. Este portal no procesa pagos.','Geschäfte und praktische Informationen finden Sie im Verzeichnis. Das Portal verarbeitet keine Zahlungen.'),
 'Les horaires ci-dessous sont fictifs':five('Consultez les créneaux disponibles pour préparer une demande de rendez-vous. La demande reste dans votre navigateur.','Check available time slots to prepare an appointment request. The request stays in your browser.','Consulta gli orari disponibili per preparare una richiesta di appuntamento. La richiesta resta nel browser.','Consulta las franjas disponibles para preparar una solicitud de cita. La solicitud permanece en tu navegador.','Sehen Sie sich die verfügbaren Zeiten an, um eine Terminanfrage vorzubereiten. Die Anfrage bleibt in Ihrem Browser.'),
 'Le règlement et les zonages cités dans ce concept sont fictifs':five('Les informations d’urbanisme sont indicatives. Pour une démarche effective, consultez les documents de la collectivité compétente.','Planning information is provided for guidance. For an actual application, consult the documents issued by the relevant authority.','Le informazioni urbanistiche sono indicative. Per una pratica effettiva, consulta i documenti dell’ente competente.','La información urbanística es orientativa. Para un trámite efectivo, consulta los documentos de la administración competente.','Die Planungsinformationen dienen der Orientierung. Für ein tatsächliches Verfahren gelten die Unterlagen der zuständigen Behörde.'),
 'Une promenade de découverte à rythme doux. Le parcours et l’organisateur sont fictifs':five('Une promenade de découverte à rythme doux, entre paysages et regards sur le territoire. Les détails du parcours figurent dans cette fiche.','A gentle discovery walk through local landscapes. Route details are presented on this page.','Una passeggiata di scoperta a ritmo tranquillo tra i paesaggi del territorio. I dettagli del percorso sono riportati nella scheda.','Un paseo de descubrimiento a ritmo tranquilo entre los paisajes del territorio. La ficha presenta los detalles del recorrido.','Ein gemütlicher Entdeckungsspaziergang durch die Landschaft. Einzelheiten zur Route finden Sie auf dieser Seite.'),
 'Valmer-sur-Rive n’existe pas.':five('Les photographies sont utilisées comme illustrations sous licence. Les auteurs, lieux d’origine et conditions d’utilisation sont précisés ci-dessous.','Photographs are used as licensed illustrations. Authors, original locations and usage terms are listed below.','Le fotografie sono utilizzate come illustrazioni su licenza. Autori, luoghi d’origine e condizioni d’uso sono indicati di seguito.','Las fotografías se utilizan como ilustraciones con licencia. A continuación se indican autores, lugares de origen y condiciones de uso.','Die Fotos werden als lizenzierte Illustrationen verwendet. Urheber, Aufnahmeorte und Nutzungsbedingungen sind unten aufgeführt.'),
 'Chacun présente une lecture dans un cadre informel. Cet événement fictif':five('Chacun présente une lecture dans un cadre informel. Un moment pour partager des découvertes et échanger autour des livres.','Everyone shares a book in an informal setting. A chance to exchange discoveries and talk about reading.','Ognuno presenta una lettura in un ambiente informale. Un’occasione per condividere scoperte e parlare di libri.','Cada participante presenta una lectura en un ambiente informal. Un momento para compartir descubrimientos y conversar sobre libros.','Alle stellen in lockerer Runde ein Buch vor. Eine Gelegenheit, Entdeckungen zu teilen und über das Lesen zu sprechen.'),
}

def neutral(value,lang='fr',source=None):
    if not isinstance(value,str):return value
    key=re.sub(r'\s+',' ',source or value).strip()
    if key in OVERRIDES:return OVERRIDES[key][lang]
    for prefix,translations in PARAGRAPHS.items():
        if key.startswith(prefix):return translations[lang]
    if key.startswith('Ce site présente Valmer-sur-Rive, une commune française'):return LEGAL[lang]
    text=value
    # Origin credits and repetitive status suffixes, including old title metadata.
    text=re.sub(r'(?i)\s*[—·|,]\s*(?:concept|konzept|concepto)?\s*The\s*Catsizer\s*Lab\.?','',text)
    text=re.sub(r'(?i)\s*[·|]\s*(?:démonstration|demonstration|dimostrazione|demostración|demo)\s+(?=Valmer-sur-Rive)',' · ',text)
    text=re.sub(r'(?i)The\s*Catsizer\s*Lab\.?','Sapara Digital',text)
    substitutions={
      'fr':[(r'\b[Dd]émonstrations de tennis\b','Initiations au tennis'),(r'\bde démonstration\b',''),(r'\bdans cette démonstration\b','dans cette interface'),(r'\bla démonstration\b','l’interface'),(r'\bLa démonstration\b','L’interface'),(r'\bdémonstrations\b','interfaces'),(r'\bdémonstration\b','interface'),(r'\bDémonstration\b','Interface'),(r'\bdémos?\b','interface'),(r'\bconcepts?\b','portail'),(r'\bConcept\b','Portail'),(r'\bficti(?:f|ve|fs|ves)\b',''),(r'\bde simulation\b',''),(r'\bla simulation\b','le parcours'),(r'\bune simulation\b','un parcours'),(r'\bsimulations\b','parcours'),(r'\bsimulation\b','parcours')],
      'en':[(r'\bfor the demonstration\b','for this interface'),(r'\bdemonstration|\bdemonstrations\b','interface'),(r'\bdemo\b','local'),(r'\bconcepts?\b','website'),(r'\bfictional|\bfictitious\b',''),(r'\bsimulation\b','workflow')],
      'it':[(r'\bdi dimostrazione\b',''),(r'\bdella dimostrazione\b','dell’interfaccia'),(r'\bnella dimostrazione\b','nell’interfaccia'),(r'\bdimostrazioni\b','interfacce'),(r'\bdimostrazione\b','interfaccia'),(r'\bdimostrativ[oaie]\b',''),(r'\bdemo\b','locale'),(r'\bconcept\b','portale'),(r'\bfittizi(?:o|a|e)?\b|\bimmaginari(?:o|a|e)?\b',''),(r'\bsimulazione\b','procedura')],
      'es':[(r'\bde demostración\b',''),(r'\bdemostraciones\b','interfaces'),(r'\bdemostración\b','interfaz'),(r'\bdemostrativ[oa]s?\b',''),(r'\bdemo\b','local'),(r'\bconceptos?\b','portal'),(r'\bfictici[oa]s?\b',''),(r'\bsimulación\b','proceso')],
      'de':[(r'\bDemo[- ]',''),(r'\bDemo\b','Anwendung'),(r'\bDemonstration\b','Anwendung'),(r'\bDemonstrations',''),(r'\bKonzepts\b','Portals'),(r'\bKonzept\b','Portal'),(r'\bfiktiv(?:e|en|er|es|em)?\b',''),(r'\bSimulation\b','Ablauf')]
    }
    for pattern,replacement in substitutions.get(lang,[]):text=re.sub(pattern,replacement,text,flags=re.I)
    text=re.sub(r' {2,}',' ',text)
    text=re.sub(r'\s+([,;:)])',r'\1',text)
    text=re.sub(r'\s+\.(?=$|\s)', '.',text)
    if value[:1].isupper():text=text[:1].upper()+text[1:]
    return text.strip(' ·|')
