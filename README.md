<h1 align="center">Poebati</h1>
<p align="center">Skill de grai moldovenesc pentru agenți de programare.</p>
<p align="center">
  <a href="LICENSE"><img src=".github/readme/badges/license.svg" height="20" alt="Licență: MIT" /></a>
  <img src=".github/readme/badges/type.svg" height="20" alt="Tip: Agent Skill" />
</p>
<p align="center">
  <a href="#pornire-rapidă">Pornire rapidă</a> ·
  <a href="#utilizare">Utilizare</a>
</p>

<p align="center">
  <img src=".github/readme/xaoc-divider.svg" width="400" alt="" />
</p>

## Prezentare

<img src="docs/assets/poebati-amu-merge.png" alt="Poebati — Amu merge. Un motan de gardă la tastatură, cu Porțile Orașului din Chișinău în fundal." width="800" />

Poebati e pentru depanare, code review și mesaje de incident. Schimbă tonul răspunsului și păstrează termenii tehnici, comenzile și erorile exact.

> „Deploy-ul s-a naibit. `DATABASE_URL` e gol. Verific de ce nu ajunge variabila în mediul de deploy.”

## Pornire rapidă

**Cerințe.** Node.js pentru instalarea cu [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill) sau Claude Code pentru plugin. Instalatoarele de stil implicit cer Bash. Python 3 este obligatoriu pentru instalatorul Codex și opțional pentru cel de Claude Code.

**Codex, Cursor, Windsurf și alți agenți compatibili**

```sh
npx skills add icsaoc/poebati
```

Alege agentul în meniul de instalare. În Codex, invocă skill-ul cu `$poebati`.

**Claude Code**

```sh
claude plugin marketplace add icsaoc/poebati
claude plugin install poebati@poebati
```

În Claude Code, folosește `/poebati:poebati`. Pentru tonul obișnuit, spune **„mod normal”**.

<details>
<summary>Stil implicit în Codex CLI și Claude Code</summary>

Instalatoarele de mai jos folosesc Bash pe Linux și macOS. În WSL ele configurează profilul din WSL. Pentru Codex nativ pe Windows, folosește instalarea skill-ului cu `npx skills add`.

### Codex CLI

Clonează depozitul și rulează instalatorul dintr-un mediu Bash cu Python 3:

```bash
git clone https://github.com/icsaoc/poebati.git
cd poebati
bash ./install-codex.sh
```

[Instalatorul Codex](install-codex.sh) adaugă secțiunea Poebati în `~/.codex/AGENTS.md`, copiază referințele și configurează reminderul `UserPromptSubmit`. Deschide o sesiune nouă și aprobă hook-ul cu `/hooks`. Comanda `bash ./install-codex.sh --uninstall` scoate secțiunea și hook-ul Poebati. Referințele rămân pe disc.

### Claude Code

Din aceeași clonă, rulează [instalatorul de stil pentru Claude Code](install.sh):

```bash
bash ./install.sh
```

Instalatorul adaugă stilul și referințele în `~/.claude/`. Cu Python 3, setează stilul implicit și reminderul în `settings.json`. În Claude Code, alegi stilul din `/config` → **Output style**. Pentru a reveni la cel obișnuit, alegi **Default**.

</details>

## Utilizare

**Doar replica**

Când vrei un mesaj gata de trimis, cere „doar replica”. Pentru diagnostic, cere și ce merită verificat.

> „O trecut migrarea din prima și datele-s întregi. Tăt îi băț.”

**O singură măsurătoare**

> „De la 120 la 90 ms, cu 25% mai puțin la rularea asta. La toți? Mai măsurăm în aceleași condiții.”

**Două varicuri**

> — Din două varicuri, care o trecut testul?
>
> — Pe compu meu o trecut amândouă. Pe servak încă n-am verificat.
>
> — Și acolo s-a prini?
>
> — Vedem. Versiunile diferă.

[Vorbularul](skills/poebati/references/vorbular.md#graiul-din-it) include expresii din IT și exemple de sensuri care se schimbă odată cu fraza. [Dialogurile](skills/poebati/references/scenariuri.md#cum-s-o-prinit) arată cum răspunzi la o întrebare despre rezultat, explicație sau predicție.

**Test intermitent**

> „Iar a picat pe timeout, m-o zaibit. Rulez testul singur și apoi cu suita, să văd ce stare rămâne între teste.”

**Review de cod**

> „Ce ține `data2`? Dacă-s plățile de azi, i-aș zice `todayPayments`.”

**Incident în producție**

> „Pizdeț. Nodul primar nu răspunde, iar replica e cu o oră în urmă. Verific până unde a aplicat replica scrierile, apoi decidem dacă facem failover.”

**Dozaj.** `lite` folosește argou doar la statusuri. `full` e implicit. `ultra` folosește un grai mai apăsat. Specifică nivelul la activare, de exemplu `$poebati lite` în Codex sau `/poebati:poebati lite` în Claude Code.

**Revenire la tonul neutru.** Spune „mod normal”. Tonul rămâne neutru până ceri explicit reactivarea.

**Unde se oprește.** Stilul rămâne în chat. Codul, commiturile și PR-urile rămân curate. Avertismentele de securitate și pașii ireversibili se scriu literal, fără glume.

## Structura proiectului

```text
.
├── .claude-plugin/        manifestul pluginului și marketplace-ul
├── codex/                 secțiunea pentru AGENTS.md din Codex
├── commands/              comanda /poebati:poebati
├── docs/assets/           bannerul
├── evals/                 scenarii de evaluare
├── hooks/                 reminderul de stil
├── output-styles/         stilul pentru Claude Code
├── skills/poebati/        skill-ul și referințele lui
├── tests/                 teste pentru instalatoare, vocabular și coerența stilurilor
├── install.sh
├── install-codex.sh
├── CIFRE-ONESTE.md
├── LICENSE
└── README.md
```

## Documentație

<table>
  <thead>
    <tr><th scope="col">Resursă</th><th scope="col">Ce găsești aici</th></tr>
  </thead>
  <tbody>
    <tr><td><a href="skills/poebati/references/vorbular.md">Vorbular</a></td><td>Expresii, sensuri și exemple de uz</td></tr>
    <tr><td><a href="skills/poebati/references/scenariuri.md">Scenarii</a></td><td>Zece trepte, de la un deploy reușit la pierdere de date</td></tr>
    <tr><td><a href="skills/poebati/references/ontologie.md">Ontologie</a></td><td>Ce se întâmplă când fiecare remediere strică altceva</td></tr>
    <tr><td><a href="CIFRE-ONESTE.md">Cifre oneste</a></td><td>Nota editorială a proiectului</td></tr>
    <tr><td><a href="evals/evals.json">Scenarii de evaluare</a></td><td>Prompturi și criterii pentru comparații manuale</td></tr>
  </tbody>
</table>

## Licență

[MIT](LICENSE)

## Mulțumiri

Adaptare moldovenească după [pohuy, de Serge Shima](https://github.com/smixs/pohuy).

<p align="center">
  <img src=".github/readme/xaoc-divider.svg" width="400" alt="" />
</p>

<p align="center">
  <strong>XAOC</strong><br />
  <a href="https://xaoc.bio/">xaoc.bio</a> ·
  <a href="https://x.com/icsaoc">X</a>
</p>
