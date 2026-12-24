# python3 uret.py : isla13/index.html ve isla13/privacy/index.html
import os
CSS=':root{color-scheme:dark}body{margin:0;background:#05080f;color:#e9edf4;font:17px/1.65 Georgia,serif}main{max-width:720px;margin:0 auto;padding:48px 20px 80px}h1{font-size:30px;margin:0 0 6px}h2{font-size:20px;color:#f4b765;margin:34px 0 6px}a{color:#f4b765}.m{color:#aeb8c8}section{border-top:1px solid #22304d;margin-top:44px;padding-top:28px}img{width:96px;border-radius:22px}'
H=lambda t,b:f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><style>{CSS}</style></head><body><main>{b}</main></body></html>'
MAIL='<a href="mailto:info@coretechtr.com">info@coretechtr.com</a>'
P={'en':('Isla 13 Privacy Policy','Updated 25 December 2026',[
('Who we are',f'Isla 13 (13. Ada in Turkish) is a story game published by Coretech. Contact: {MAIL}.'),
('What stays on your device','The name you write on the passenger list, your progress, your choices, your language and your sound settings are stored on your device only. We do not receive them. They are deleted when you delete the app.'),
('Ads','The free version shows ads from Google AdMob. Google may process your device identifier, IP address (approximate location), app interactions, ad data and diagnostic data to show and measure ads and to prevent fraud. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent before ads are requested. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses this data</a>. The app does not ask for permission to track you across other companies’ apps on iPhone and iPad.'),
('Purchases','The full story is a single purchase handled by Apple or Google. We do not see your card or payment details. After the purchase no ads are shown.'),
('Accounts and analytics','There is no account and no sign-in. We do not use our own analytics service and we do not sell your data.'),
('Age','The game contains frightening scenes and is not directed at children under 13.'),
('Your rights',f'You can reset your advertising ID or limit ad personalisation in your device settings. For questions about your data write to {MAIL}.')]),
'tr':('13. Ada Gizlilik Politikası','Güncelleme: 25 Aralık 2026',[
('Biz kimiz',f'13. Ada (İngilizce ve Almanca adı Isla 13) Coretech tarafından yayınlanan bir hikaye oyunudur. İletişim: {MAIL}.'),
('Cihazında kalanlar','Yolcu listesine yazdığın ad, kaldığın yer, seçimlerin, dilin ve ses ayarların yalnızca cihazında saklanır. Bize gelmez. Uygulamayı silince silinir.'),
('Reklamlar','Ücretsiz sürümde Google AdMob reklamları gösterilir. Google, reklam göstermek, ölçmek ve sahteciliği önlemek için cihaz kimliğini, IP adresini (yaklaşık konum), uygulama etkileşimlerini, reklam verilerini ve tanılama verilerini işleyebilir. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre’de oyun reklam istemeden önce iznini sorar. <a href="https://policies.google.com/technologies/partner-sites">Google bu verileri nasıl kullanır</a>. Uygulama iPhone ve iPad’de seni başka şirketlerin uygulamalarında takip etme izni istemez.'),
('Satın alma','Hikayenin tamamı Apple ya da Google üzerinden yapılan tek bir satın almadır. Kart ve ödeme bilgilerini görmeyiz. Satın aldıktan sonra reklam çıkmaz.'),
('Hesap ve analiz','Hesap ve giriş yoktur. Kendi analiz hizmetimizi kullanmayız ve verilerini satmayız.'),
('Yaş','Oyunda korkutucu sahneler vardır ve 13 yaşından küçük çocuklara yönelik değildir.'),
('Hakların',f'Cihaz ayarlarından reklam kimliğini sıfırlayabilir ya da reklam kişiselleştirmeyi kapatabilirsin. Verilerinle ilgili sorular için {MAIL}.')]),
'de':('Isla 13 Datenschutz','Stand: 25. Dezember 2026',[
('Wer wir sind',f'Isla 13 (auf Türkisch 13. Ada) ist ein Story-Spiel von Coretech. Kontakt: {MAIL}.'),
('Was auf deinem Gerät bleibt','Der Name auf der Fahrgastliste, dein Fortschritt, deine Entscheidungen, deine Sprache und deine Toneinstellungen werden nur auf deinem Gerät gespeichert. Wir erhalten sie nicht. Beim Löschen der App werden sie gelöscht.'),
('Werbung','Die kostenlose Version zeigt Werbung von Google AdMob. Google kann deine Gerätekennung, IP-Adresse (ungefährer Standort), App-Interaktionen, Werbedaten und Diagnosedaten verarbeiten, um Werbung anzuzeigen, zu messen und Betrug zu verhindern. Im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz fragt das Spiel nach deiner Einwilligung, bevor Werbung geladen wird. <a href="https://policies.google.com/technologies/partner-sites">So verwendet Google diese Daten</a>. Auf iPhone und iPad bittet die App nicht um die Erlaubnis, dich in Apps anderer Unternehmen zu verfolgen.'),
('Kauf','Die ganze Geschichte ist ein einmaliger Kauf über Apple oder Google. Wir sehen deine Karten- und Zahlungsdaten nicht. Nach dem Kauf erscheint keine Werbung mehr.'),
('Konto und Analyse','Es gibt kein Konto und keine Anmeldung. Wir nutzen keinen eigenen Analysedienst und verkaufen deine Daten nicht.'),
('Alter','Das Spiel enthält gruselige Szenen und richtet sich nicht an Kinder unter 13 Jahren.'),
('Deine Rechte',f'In den Geräteeinstellungen kannst du deine Werbe-ID zurücksetzen oder personalisierte Werbung begrenzen. Fragen zu deinen Daten: {MAIL}.')])}
os.makedirs('isla13/privacy',exist_ok=True)
b='<p class="m"><a href="#en">English</a> · <a href="#tr">Türkçe</a> · <a href="#de">Deutsch</a></p>'+''.join(f'<section id="{l}" lang="{l}"><h1>{t}</h1><p class="m">{d}</p>'+''.join(f'<h2>{h}</h2><p>{x}</p>' for h,x in q)+'</section>' for l,(t,d,q) in P.items())
open('isla13/privacy/index.html','w').write(H('Isla 13 Privacy Policy',b))
S=[('en','Isla 13','No road leads to this island. An interactive story game in 13 chapters.','Help','Lost your purchase after reinstalling? Open the chapter screen and tap “Restore purchase”. For anything else write to'),('tr','13. Ada','Bu adaya gelen yol yok. 13 bölümlük, seçimli bir hikaye oyunu.','Yardım','Yeniden kurduktan sonra satın alımın görünmüyorsa bölüm ekranında “Satın alımı geri yükle”ye dokun. Diğer konular için:'),('de','Isla 13','Auf diese Insel führt keine Straße. Eine interaktive Geschichte in 13 Kapiteln.','Hilfe','Ist dein Kauf nach einer Neuinstallation weg? Tippe im Kapitelbildschirm auf „Kauf wiederherstellen“. Bei anderen Fragen schreib an')]
open('isla13/index.html','w').write(H('Isla 13','<img src="icon.png" alt="Isla 13">'+''.join(f'<section lang="{l}"><h1>{t}</h1><p>{x}</p><h2>{h}</h2><p>{y} {MAIL}.</p></section>' for l,t,x,h,y in S)+'<p><a href="privacy/">Privacy · Gizlilik · Datenschutz</a></p>'))
open('app-ads.txt','w').write('google.com, pub-9759921665619528, DIRECT, f08c47fec0942fa0\n')
open('index.html','w').write(H('Coretech','<h1>Coretech</h1><p><a href="isla13/">Isla 13 / 13. Ada</a></p>'))
open('.nojekyll','w').close()
