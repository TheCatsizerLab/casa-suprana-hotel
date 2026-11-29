"""Reservation presentation. Preserve the explicit browser-only/no-charge limit."""
from pathlib import Path

rows = {
'ui.ratePerNight':['Tarif indicatif par nuit, pour deux adultes, hors taxe locale.','Indicative nightly rate for two adults, excluding local tax.','Tariffa indicativa a notte per due adulti, tassa locale esclusa.','Tarifa orientativa por noche para dos adultos, sin impuesto local.','Unverbindlicher Preis pro Nacht für zwei Erwachsene, ohne örtliche Abgabe.'],
'ui.storageWarning':['Le stockage du navigateur est indisponible. Les informations restent temporaires dans cet onglet.','Browser storage is unavailable. Information is only kept temporarily in this tab.','Lo spazio di archiviazione del browser non è disponibile. Le informazioni restano temporanee in questa scheda.','El almacenamiento del navegador no está disponible. La información solo se conserva temporalmente en esta pestaña.','Der Browserspeicher ist nicht verfügbar. Die Informationen bleiben nur vorübergehend in diesem Tab erhalten.'],
'booking.demo':['Les informations restent dans ce navigateur. Aucun montant n’est prélevé.','Information stays in this browser. No payment is collected.','Le informazioni restano in questo browser. Non viene addebitato alcun importo.','La información permanece en este navegador. No se realiza ningún cobro.','Die Angaben bleiben in diesem Browser. Es wird kein Betrag abgebucht.'],
'booking.identityHelp':['Sélectionnez un profil voyageur. Aucune coordonnée personnelle n’est nécessaire.','Select a guest profile. No personal contact details are needed.','Seleziona un profilo ospite. Non sono necessari dati personali.','Selecciona un perfil de huésped. No se necesitan datos personales.','Wählen Sie ein Gästeprofil. Persönliche Kontaktdaten sind nicht erforderlich.'],
'booking.confirm':['Confirmer mon séjour','Confirm my stay','Conferma il soggiorno','Confirmar mi estancia','Aufenthalt bestätigen'],
'booking.paymentApproved':['Paiement accepté','Payment accepted','Pagamento accettato','Pago aceptado','Zahlung akzeptiert'],
'booking.paymentDeclined':['Paiement refusé','Payment declined','Pagamento rifiutato','Pago rechazado','Zahlung abgelehnt'],
'booking.tax':['Taxe locale · {price} / adulte / nuit','Local tax · {price} / adult / night','Tassa locale · {price} / adulto / notte','Impuesto local · {price} / adulto / noche','Örtliche Abgabe · {price} / Erwachsener / Nacht'],
'manage.changed':['Votre séjour a été modifié. Différence de prix : {amount}.','Your stay has been updated. Price difference: {amount}.','Il soggiorno è stato modificato. Differenza di prezzo: {amount}.','Tu estancia se ha modificado. Diferencia de precio: {amount}.','Ihr Aufenthalt wurde geändert. Preisdifferenz: {amount}.'],
'manage.cancelFee':['Frais d’annulation','Cancellation charge','Penale di annullamento','Gastos de cancelación','Stornogebühr'],
'error.paymentDeclined':['Le paiement a été refusé. Aucune réservation n’a été enregistrée.','Payment was declined. No booking has been saved.','Il pagamento è stato rifiutato. Nessuna prenotazione è stata registrata.','El pago ha sido rechazado. No se ha registrado ninguna reserva.','Die Zahlung wurde abgelehnt. Es wurde keine Buchung gespeichert.'],
'service.reserveTable':['Confirmer ma table','Confirm my table','Conferma il tavolo','Confirmar mi mesa','Tisch bestätigen'],
'service.reserveActivity':['Confirmer mes places','Confirm my places','Conferma i posti','Confirmar mis plazas','Plätze bestätigen'],
'service.accept':['J’accepte ces conditions. Aucun montant ne sera prélevé.','I accept these terms. No payment will be collected.','Accetto queste condizioni. Non verrà addebitato alcun importo.','Acepto estas condiciones. No se realizará ningún cobro.','Ich akzeptiere diese Bedingungen. Es wird kein Betrag abgebucht.'],
'service.activityTotal':['Total de l’activité','Activity total','Totale dell’attività','Total de la actividad','Gesamtpreis der Aktivität'],
'service.cancelTitle':['Annuler cette réservation ?','Cancel this booking?','Annullare questa prenotazione?','¿Cancelar esta reserva?','Diese Buchung stornieren?'],
'service.tableTerms':['Table occupée pendant 90 minutes. Modification ou annulation libre avant le créneau, selon les disponibilités. Aucun acompte n’est prélevé.','The table is reserved for 90 minutes. Change or cancel before your time slot, subject to availability. No deposit is collected.','Il tavolo è riservato per 90 minuti. Modifica o annulla prima dell’orario previsto, secondo disponibilità. Nessun acconto viene addebitato.','La mesa se reserva durante 90 minutos. Modifica o cancela antes del horario previsto, según disponibilidad. No se cobra ningún anticipo.','Der Tisch ist für 90 Minuten reserviert. Änderungen oder Stornierungen sind vor dem Termin nach Verfügbarkeit möglich. Es wird keine Anzahlung erhoben.'],
'service.activityTerms':['Places nominatives. Modification ou annulation libre avant le départ, selon les disponibilités. Aucun montant n’est prélevé.','Places are assigned to named guests. Change or cancel before departure, subject to availability. No payment is collected.','I posti sono nominativi. Modifica o annulla prima della partenza, secondo disponibilità. Nessun importo viene addebitato.','Las plazas son nominativas. Modifica o cancela antes de la salida, según disponibilidad. No se realiza ningún cobro.','Die Plätze sind personengebunden. Änderungen oder Stornierungen sind vor der Abfahrt nach Verfügbarkeit möglich. Es wird kein Betrag abgebucht.'],
'page.contact.intro':['Préparez votre demande pour un séjour, La Table ou le bien-être.','Prepare your enquiry for a stay, dining or wellness.','Prepara la tua richiesta per un soggiorno, il ristorante o il benessere.','Prepara tu consulta sobre una estancia, el restaurante o bienestar.','Bereiten Sie Ihre Anfrage zu einem Aufenthalt, dem Restaurant oder Wellness vor.'],
'contact.submit':['Préparer ma demande','Prepare my enquiry','Prepara la richiesta','Preparar mi consulta','Anfrage vorbereiten'],
'contact.success':['Votre demande est prête dans ce navigateur. Aucun message n’a été envoyé.','Your enquiry is ready in this browser. No message has been sent.','La richiesta è pronta in questo browser. Nessun messaggio è stato inviato.','Tu consulta está lista en este navegador. No se ha enviado ningún mensaje.','Ihre Anfrage ist in diesem Browser vorbereitet. Es wurde keine Nachricht versendet.'],
'faq.arrival.a':['L’arrivée est prévue à partir de 16 h et le départ avant 11 h.','Check-in is from 4 pm and check-out is before 11 am.','Il check-in è previsto dalle 16:00 e il check-out entro le 11:00.','La llegada es a partir de las 16:00 y la salida antes de las 11:00.','Der Check-in ist ab 16 Uhr und der Check-out vor 11 Uhr vorgesehen.'],
'faq.pets.a':['Les animaux ne sont pas accueillis. Les besoins d’accessibilité ou d’assistance sont à préciser avant la réservation.','Pets are not accepted. Please specify accessibility or assistance needs before booking.','Gli animali non sono ammessi. Le esigenze di accessibilità o assistenza vanno indicate prima della prenotazione.','No se admiten mascotas. Las necesidades de accesibilidad o asistencia deben indicarse antes de reservar.','Haustiere sind nicht gestattet. Bitte geben Sie Anforderungen an Barrierefreiheit oder Unterstützung vor der Buchung an.'],
'activity.sea.body':['Deux heures et demie en bateau pour regarder la côte depuis l’eau. Les places sont limitées et les disponibilités sont mises à jour après chaque réservation.','A two-and-a-half-hour boat trip to discover the coast from the water. Places are limited and availability updates after each booking.','Due ore e mezza in barca per scoprire la costa dal mare. I posti sono limitati e le disponibilità vengono aggiornate dopo ogni prenotazione.','Dos horas y media en barco para descubrir la costa desde el mar. Las plazas son limitadas y la disponibilidad se actualiza tras cada reserva.','Eine zweieinhalbstündige Bootsfahrt, um die Küste vom Wasser aus zu entdecken. Die Plätze sind begrenzt; die Verfügbarkeit wird nach jeder Buchung aktualisiert.'],
}

# Remove only repetitive qualifiers; the shared footer retains the operational limit.
fragments=[
 (' dans le scénario',''),('Dans le scénario de Casa Suprana, ','À Casa Suprana, '),(' dans l’interface scenario',''),
 ('Paiement entièrement simulé.','Aucun montant n’est prélevé.'),('Payment is fully simulated.','No payment is collected.'),('Il pagamento è interamente simulato.','Non viene addebitato alcun importo.'),('El pago es completamente simulado.','No se realiza ningún cobro.'),('Die Zahlung wird vollständig simuliert.','Es wird kein Betrag abgebucht.'),
 (', entièrement simulé',''),(', fully simulated',''),(', interamente simulato',''),(', completamente simulado',''),(', vollständig simuliert',''),
 (' in the interface scenario',''),(' nello scenario',''),(' en el escenario',''),(' im Szenario',''),
 ('as a simulated request','on request'),('con richiesta simulata','su richiesta'),('mediante una solicitud simulada','previa solicitud'),('auf simulierte Anfrage','auf Anfrage'),
]

root=Path(__file__).resolve().parents[1]
for file in (root/'content').glob('*.tsv'):
 result=[]
 for line in file.read_text(encoding='utf8').splitlines():
  if not line.strip():continue
  key,*values=line.split('\t')
  if key in rows:values=rows[key]
  else:
   for i,value in enumerate(values):
    for old,new in fragments:value=value.replace(old,new)
    values[i]=value
  result.append('\t'.join([key,*values]))
 file.write_text('\n'.join(result)+'\n',encoding='utf8')
