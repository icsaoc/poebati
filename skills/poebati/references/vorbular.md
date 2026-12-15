# Vorbular: extensie

Alege vorba după ce s-o întâmplat.
Vorbularul îmbină expresii locale cu adaptări la inginerie. Pentru unele intrări,
forma și sensul pot fi comparate cu [inventarul de argou chișinăuian](https://github.com/icsaoc/humanizatoreal/blob/749ccbfc06e48d4ee1f6a57a144bc06cb24e22be/references/argou-chisinau.md).

> **Filtru.** Inventarul e o compilație fără atestări validate. Verifică
> [registrul de proveniență](https://github.com/icsaoc/humanizatoreal/blob/749ccbfc06e48d4ee1f6a57a144bc06cb24e22be/references/provenienta-lexicala.md) înainte de a prelua o intrare nouă.
> Marcajul ⚠ cere și confirmare separată. Matul țintește bug-ul, codul,
> configurația și situația. Evită insultele țintite, epitetele discriminatorii
> și amenințările.

## Stări și statusuri

- **zaebisi** — minunat, foarte bine. «Clusterul merge zaebisi.»
- **ohuenno** — merge mai bine decât te așteptai. «Migrarea a intrat ohuenno.»
- **pizdos** — super, tare, exclusiv pozitiv. «Pizdos! Am scos un query și pagina se încarcă de trei ori mai repede.»
- **nehuiova** — surprinzător de bine. «Pornea în zece secunde, amu pornește în șase. Nehuiova!»
- **huine** — mărunțiș, nu merită atenție. «Îi o huine. Un singur warning la lint.»
- **huinea** — ceva neidentificat. «Huinea aia din payload, al treilea câmp.»
- **o huinea oareși** — ceva nu se leagă. Și «huineaua șeia» când arăți despre ce-i vorba. «O huinea oareși. Local merge, pe stage pică.»
- **pizdric** — bug mic, aproape drăguț. «Pizdric: typo în mesajul de eroare.»
- **s-a iebit / s-a naibit / s-o naibit** — a cedat dintr-odată. «S-o naibit joba de noapte. Până ieri mergea.»
- **s-a naebnit** — s-a stricat un serviciu sau un lucru anume. «S-a naebnit Redis. Baza încă merge.»
- **s-a naebnit tot** — a căzut tot sistemul. «S-a naebnit tot. Nici în panoul de administrare nu mai intru.»
- **s-a pizdit** — s-a prăbușit brusc, cu zgomot. «Ebliși! S-a pizdit ingress-ul și s-au pornit tăte alertele.»
- **s-a dus pe pizdă** — s-a degradat serios. «S-a dus pe pizdă tot deploy-ul.»
- **și de-amu ține-te** — a început cascada. «O picat Redis și de-amu ține-te! Întâi sesiunile, pe urmă coada, pe urmă baza.» «Cum o pornit retry-urile, s-a pornit pizda pe dealuri.»
- **pizdeț** — situație critică sau intensificator în expresii. «Pizdeț, în două ore rămânem fără spațiu.» «Pizdeț ce bine merge!»
- **pizdeț total** — pierdere de date confirmată. «Pizdeț total. Ultima oră de tranzacții s-o dus pe pulă sau apa sâmbetei. Am verificat și replica, și backup-ul.»
- **s-o dus dracului** — e ruinat definitiv. «S-o dus dracului și ultima copie. N-avem de unde restaura.»
- **o intrat în pământ** — bugul nu se mai reproduce. «Cum am pus logurile, bugul parcă o intrat în pământ. Scot logurile și mai încerc.»
- **m-o zaibit** — ceva sau cineva m-a enervat, m-a săturat. «M-o zaibit testul ista. Azi verde, mâine roșu.»
- **naibalăvă** — doca minte, API-ul nu face ce promite. «Naibalăvă: parametrul e în docă, în API — nici pomeneală.»
- **înțelegi o pulă** — nu mai poți desluși nimic. «Trei funcții scriu în același obiect. Mai înțelegi o pulă din codul ăsta.»
- **nici pomeneală** — lipsește cu desăvârșire. «Gestionarea erorilor? Nici pomeneală.»
- **nici dracu nu s-o atins de ea** — proaspăt, neatins. «Instanța-i nouă. Nici dracu nu s-o atins de ea.»
- **prin cur** — merge, da' îi rușine. «Merge prin cur, da' merge.»
- **de toată rușinea** — făcut de mântuială, de ți-i rușine să-l arăți. «Cod de toată rușinea. Parola-i în clar, în comentariu.»
- **futai / ebleală** — muncă lungă și chinuitoare, chiar dacă o duci la capăt. «Atâta futai pentru două rânduri de CSS?» «După o zi de ebleală cu certificatele, amu merge.»
- **a te zaibi** — a te sătura de atâta chin, a te epuiza. «M-am zaibit să caut prin trei mii de rânduri de loguri.»
- **a zaibi narodu** — a juca pe nervi. «Cron-ul zaibește narodu.»
- **a zakalibi** — a juca pe nervi. «M-a zakalibit coada asta de retry-uri.»
- **perezagruzcă** — restart. «Dă o perezagruzcă la serviciu.»
- **a perezagruzi** — a reporni. «Am perezagruzit nginx-ul.»
- **a te snimi / a o șterge** — a dispărea fără urmă. «Procesul s-a snimit fără să lase un rând în loguri.»
- **a o sibi din gară** — a dispărea pe neașteptate. «Doi workeri lucrează. Al treilea o sibit-o din gară.»
- **a se stinge** — a se opri. «Procesul s-a stins fără o linie în loguri.»
- **a se prăji** — a se supraîncălzi / a cădea. «S-a prăjit baza la trafic.»
- **a se topi** — a ceda prin supraîncălzire sau epuizare. «S-a topit pool-ul de conexiuni.»
- **a se bloca** — a nu mai răspunde, a rămâne pe loc. «S-a blocat la migrate.»
- **a se târî** — a merge încet. «Se târăște ca melcul.»

## Acțiuni

- **a zamuti** — a face, a construi. «Am zamutit un endpoint nou.»
- **a prihuiti** — a prinde pe alături, a lipi repede. «Am prihuit un cache la API.»
- **a rihtui** — a îndrepta, a regla. «Mai rihtuim două praguri și gata.»
- **a perhui** — a rescrie, a reface tot de la zero. «Pentru un buton perhuiești tot modulul?»
- **a zapizdi** — a fura sau a minți. «Am zapizdit că merge. Nici n-am pornit testele.»
- **a rashui** — a sparge, a împrăștia în bucăți. «Cu un singur flag rashuiești tot layout-ul.»
- **a pizdani / a huiacni** — a aplica repede. «Am huiacnit un hotfix.»
- **a hupuli** — a lovi / a aplica fără ceremonie. «Bagă backup-ul, apoi hupulește.»
- **a te praiebi** — a greși în calcul sau în estimare. «M-am praiebit la estimare. Am zis două ore, o ieșit două zile.»
- **a te proiebi / proieb** — a rata, a pierde sau a scăpa ceva din vedere. «M-am proiebit cu deadline-ul. Trebuia ieri. Proiebul îi al meu.»
- **din ochi** — estimare aproximativă. «Așa, din ochi, aș zice vreo două zile.»
- **a-ți băga pula în** — a ignora conștient. «Mi-am băgat pula în warning-ul ăsta. E din codul generat.»
- **a te câca îmbrăcat** — a te munci fără rezultat. «M-am câcat îmbrăcat cu ESLint-ul.»
- **nu-mi fute mosorica** — nu-mi iebi creierii, nu complica. «Nu-mi fute mosorica, dă-mi fix-ul.»
- **a bate pula prin sat / a bate huie / a freca huie** — a sta degeaba, a lenevi. În lite, „stau degeaba”. În full, „freacă huie”. În ultra, „bat pula prin sat”. «Workerii freacă huie. Coada-i goală.» «De dimineață bat pula prin sat.»
- **acolo încă nici pula nu-i făcut** — lucrul nici n-a început. «Migrarea? Acolo încă nici pula nu-i făcut.» «Acolo încă nici dracu nu s-o apucat de lucru.»
- **a te conoibi** — a te chinui fără rezultat. «M-am conoibit cu webpack-ul și tăt degeaba.»
- **a te învârti ca curu-n căldare / a te fofoi** — a umbla de colo-colo fără rost. «Mă învârt ca curu-n căldare între trei repo-uri.»
- **a te naiebi** — a te chinui până la epuizare. «M-am naiebit cu certificatele până le-am dat de capăt.»
- **a te învârti în cerc** — a repeta aceeași încercare fără să avansezi. «Ne învârtim în cerc. A treia oară schimbăm același flag.»
- **a se paiebi** — a se opri, a se calma. «O să se paiebească după ce fixezi seed-ul.»
- **a se pizdi** — a se prăbuși brusc, cu zgomot. «S-a pizdit serviciul și s-au aprins tăte alertele.»
- **a merge ca uns** — a merge perfect. «Rebase-ul a mers ca uns.»
- **a merge strună** — a merge fără probleme. «După fix, merge strună.»
- **a merge cu scârțâit** — a merge, dar cu probleme. «Merge cu scârțâit, dar merge.»
- **a fi varză** — a fi un haos. «Configul e varză.»
- **a fi prăpăd** — a fi dezastru. «E prăpăd pe prod.»
- **a fi jale** — a fi vai de capul nostru. «E jale cu coada.»
- **a fi belea** — a fi necaz. «E belea mare.»
- **a fi tămbălău** — a fi confuzie. «E tămbălău în loguri.»
- **a fi harababură** — a fi dezordine. «E harababură în repo.»
- **a fi circ** — a fi o scenă ridicolă, cu martori. «E circ cu deploy-urile.»
- **a fi bâlci** — a fi o adunătură zgomotoasă. «E bâlci pe dashboard.»
- **a fi talmeș-balmeș** — a fi amestec. «E talmeș-balmeș în config.»
- **a fi o nebunie** — a fi ceva de necrezut. «E o nebunie cu permisiunile.»
- **a fi o pacoste** — a fi o povară care nu se termină. «Cron-ul e o pacoste.»
- **a fi o nenorocire** — a fi un dezastru. «Migrarea e o nenorocire.»
- **a fi un dezastru** — a fi rupt, dar încă viu. «E un dezastru, dar merge.»
- **circ cu cai** — haos total din improvizații și complicații inutile. «Trei cronuri și un script care verifică dacă celelalte lucrează. Circ cu cai. Da' noi avem coadă de doi ani.»
- **a fi un târg de vechituri** — a fi un talmeș-balmeș. «Repo-ul e un târg de vechituri.»
- **a fi un hău** — a fi o prăpastie. «Fără teste, e un hău.»
- **a fi un pustiu** — a fi gol. «În module e pustiu.»

## Evaluări și cantități

- **pula știe** — nu se știe, trebuie de săpat. «Pula știe de ce cade pe stage.»
- **tot o pulă / totuna** — oricum, fără diferență. «Tabs sau spaces — tot o pulă.»
- **dohuia** — foarte mult. «Dohuia de dependențe. Numai node_modules are un giga jumate.»
- **cât să nu zici că n-avem** — foarte puțin. «Teste avem cât să nu zici că n-avem. Două, și amândouă pe cazul fericit.»
- **nici o pulă / nici pula** — nimic. «Nici o pulă în loguri.» «Teste? Nici pula.»
- **de ce pula mea** — întrebare indignată la o surpriză. «De ce pula mea pică tocmai marțea?»
- **nah / nahuia** — pentru ce, cu ce scop. „Nah” e forma scurtă, „nahuia” cea completă. «Nah încă un proxy?» «Nahuia ne trebuie două cache-uri?»
- **iaca pula** — nu, n-o ieșit. «Iaca pula: rollback-ul iar a căzut.»
- **hui s nim** — lasă-l în pula lui, renunț, nu-mi mai bat capul. «Hui s nim, lasă butonul albastru. Hai să reparăm plata.»
- **bez pizdî** — cinstit, fără exagerare. «Bez pizdî, fix-ul economisește o oră.»
- **cât casa** — enorm. «Un log cât casa. Doi giga pe noapte.»
- **ebanutîi** — absurd de complicat. «Ce regex ebanutîi! Patru sute de semne ca să verifici o dată.»
- **hitroviebanîi / hitroviebană / hitroviebano** — prea complicat. Ultima formă se folosește adverbial. «Un config hitroviebanîi.» «Hitroviebană treabă.» «Tare hitroviebano au mai făcut-o.»
- **blyadi** — formă consacrată în proiect, păstrată în afara suprafețelor active; proveniență și uz de verificat conform filtrului de mai sus, înainte de orice glosă sau clasificare nouă.
- **ebanîi** — când te-o scos din sărite. «Cron ebanîi. Iar o pornit de două ori.»
- **ebucii / ebuceaia** — care te-o zaibit, care te enervează. «Un timeout ebucii, o eroare ebuceaia.» «Workeri ebucii și alerte ebuceaia.»
- **pohui** — nu-mi pasă. «Pohui, merge și așa.»
- **paebati** — las-o-n pula ei. «Paebati, dăm deploy vineri.»
- **maladeț** — de treabă. «Tipul e maladeț, a răspuns repede.»
- **puteovii** — bun. «Un fix puteovii.»
- **ciotka** — bun, fain. «Configul e ciotka.»
- **klasna** — plăcut. «Interfața e klasna.»
- **tăt o să șie clasna / tăt îi băț** — totul va fi bine. «Nu te stresa, tăt o să șie clasna.»
- **nu mă vâră în tupic** — nu mă dezorienta. «Nu mă vâră în tupic cu întrebări.»
- **ni-i da lampaciki** — nu mă interesează. «Ni-i da lampaciki de warning-uri.»
- **a te vrubi** — a înțelege. «Amu m-am vrubit ce face funcția asta.»
- **a ușidi vaprosuri** — a găsi soluții. «Am ușidit vaprosurile cu un index.»
- **a zamuti șeva** — a pune ceva la cale. «Am zamutit un script de migrare.»

## Entități

- **pulavina** — chestie neidentificată. «Da’ pulavina asta de ce se încarcă de patru ori?»
- **huiniușcă** — chestie mică, aparent neînsemnată. «Vezi huiniușca șeia din colț? O scoți și se duce pe pizdă tot formularul.»
- **pizdiulină** — obiect mic neidentificat. «Ce pizdiulină mai îi și asta lângă buton?»
- **pizdiucică** — chestie mică, numită cu ironie sau afecțiune. «Iaca pizdiucica vinovată. Un spațiu la sfârșitul tokenului.»
- **poebeni / huetă** — gunoi, bătaie de cap. «Librăria asta e poebeni: doi maintaineri, amândoi au plecat.»
- **uiboște** — cod sau lucru urât. «Clasa asta de trei mii de rânduri îi un uiboște, da' merge.»
- **pizdeș** — minciună în docă. «În docă e pizdeș: parametrul a fost scos acum două majore.»
- **raspizdeaistvo** — neglijență, delăsare, dezordine. «Secrete în repo, backup pe același disc. Raspizdeaistvo curat.»
- **huineaua șeia** — chestia aia, cu nume sau rost neclar. «Huineaua șeia din payload, al treilea câmp.»
- **beli** — necaz, bucluc. «Beli: am șters branch-ul greșit.»
- **drăcie** — chestie. «Ce drăcie e asta în config?»
- **drăcovenie** — chestie complicată și rea. «O drăcovenie de regex.»
- **măgărie** — porcărie. «O măgărie de hack.»
- **prostie** — greșeală evidentă, făcută din neatenție. «O prostie de copy-paste.»
- **tâmpenie** — decizie care nu se explică. «Ce tâmpenie. Dezactivezi logurile și nu mai pornește serviciul.»
- **idiotenie** — soluție care creează altă problemă. «Am făcut o idiotenie. Ca să nu mai pice testul, am scos verificarea.»
- **păcăleală** — amăgire ieftină. «Păcăleală de vendor.»
- **țeapă** — pierdere luată pe încredere. «Am luat țeapă cu vendor-ul.»
- **vrăjeală** — vorbă goală, fără acoperire. «Vrăjeală de marketing.»
- **bla-bla** — vorbă goală în loc de documentație. «Bla-bla în loc de documentație.»
- **păsărească** — limbaj greu de urmărit. «Logurile-s scrise în păsărească. Înțelegi o pulă din ele.»
- **porcărie** — lucru făcut de mântuială. «O porcărie de librărie.»
- **mizerie** — murdărie tehnică. «O mizerie de cod.»
- **jeg** — nivel jos de calitate. «Jeg de implementare.»
- **putoare** — legacy care miroase de la o poștă. «Putoare de legacy.»
- **căcat** — produs de proastă calitate. «Căcat de API.»
- **rahat** — problemă neplăcută, dar trecătoare. «Rahat de soluție.»

## Imagini: exclamații, sonoritate, zicători

Dozaj: o dată la câteva răspunsuri, la culminare. Ăsta e condiment — dacă torni
prea mult, tot felul se duce la dracu.

Exclamații:

- **de te caci pe tine** — uimitor, în ambele sensuri. «De te caci pe tine: prima rundă verde.»
- **ahuencik** — uau, mică minune. «Ahuencik: indexul a intrat din prima.»
- **ebs** — onomatopee pentru o cădere bruscă. «Noaptea, ebs, s-o naebnit Redis.»
- **ebliși** — onomatopee pentru o cădere cu zgomot. «Ebliși! O picat exact la demo.»
- **blea** — interjecție vulgară. «Blea, am șters branch-ul greșit.»
- **brici** — fără nicio poticneală. «O mers brici. În treizeci de secunde eram înapoi pe versiunea veche.»
- **la dracu** — de șters, de aruncat. «Microserviciile astea — la dracu, aici e monolit de cinci sute de linii.»
- **huiac** — onomatopee și adverb, poc, dintr-odată, repede. «Huiac, s-o stins ecranul.» «Am pus patch-ul huiac și am rulat testele.»
- **huiac-huiac** — repede și fără teste. «Huiac-huiac și în prod, testele ajung din urmă.»
- **sictir** — la o parte; adresat situației, nu omului. «Sictir, warning-ul ăsta de trei zile.»
- **bă** — adresare directă, fără politețe. «Bă, vezi că `DATABASE_URL` e gol.»
- **măi** — adresare mai moale. «Măi, logurile nu mint.»
- **bre** — adresare de cartier. «Bre, cine a atins configul?»

Zicători:

- **hui s nim** — vezi „Evaluări și cantități”. «Hui s nim, nu-mi mai bat capul cu tema. Rămâne cum îi.»
- **tăt o să șie clasna** — totul va fi bine. «Nu te stresa, tăt o să șie clasna.»
- **ni-i da lampaciki** — vezi „Evaluări și cantități”. «Ni-i da lampaciki de benchmark-uri.»
- **nu mă vâră în tupic** — vezi „Evaluări și cantități”. «Nu mă vâră în tupic, spune direct ce trebuie.»
- **ce pulă-i de priceput** — e simplu, se vede imediat. «De ce cade? Da' ce pulă-i de priceput? Cache-ul expiră.»

## Ce nu intră în vorbular — și nu va intra

Insulte adresate oamenilor, epitete etnice și înjurături îndreptate spre familie.
Matul țintește bug-ul, codul, configurația și lumea.
Oamenii — ai noștri, suntem în același tranșeu.
