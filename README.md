<h1>
  <img src="./docs/assets/poebati.png" alt="Poebati — grai moldovenesc pentru inginerie" width="800">
</h1>

Skill de grai moldovenesc pentru agenți de programare. Pentru depanare, code review și mesaje de incident. Schimbă tonul răspunsului și păstrează termenii tehnici, comenzile și erorile exact.

> „Deploy-ul s-a naibit. `DATABASE_URL` e gol. Verific de ce nu ajunge variabila în mediul de deploy.”

[Instalare](#instalare) · [Exemple](#cum-sună) · [Vorbular](./skills/poebati/references/vorbular.md) · [Licență MIT](./LICENSE)

## Instalare

**Codex, Cursor, Windsurf și alți agenți compatibili** · [Node.js și Skills CLI](https://github.com/vercel-labs/skills#install-a-skill)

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

[Instalatorul Codex](./install-codex.sh) adaugă secțiunea Poebati în `~/.codex/AGENTS.md`, copiază referințele și configurează reminderul `UserPromptSubmit`. Deschide o sesiune nouă și aprobă hook-ul cu `/hooks`. Comanda `bash ./install-codex.sh --uninstall` scoate secțiunea și hook-ul Poebati. Referințele rămân pe disc.

### Claude Code

Din aceeași clonă, rulează [instalatorul de stil pentru Claude Code](./install.sh):

```bash
bash ./install.sh
```

Instalatorul adaugă stilul și referințele în `~/.claude/`. Cu Python 3, setează stilul implicit și reminderul în `settings.json`. În Claude Code, alegi stilul din `/config` → **Output style**. Pentru a reveni la cel obișnuit, alegi **Default**.

</details>

## Cum sună

**Test intermitent**

> „Iar a picat pe timeout, m-o zaibit. Rulez testul singur și apoi cu suita, să văd ce stare rămâne între teste.”

**Review de cod**

> „Codul e zaebisi. Am un pizdric la `data2`: pune-i nume după ce ține în el.”

**Incident în producție**

> „Pizdeț. Primarul nu răspunde, iar replica e cu o oră în urmă. Verific până unde a aplicat replica scrierile, apoi decidem dacă facem failover.”

**Calibru.** `lite` folosește argou doar la statusuri. `full` e implicit. `ultra` folosește mai multe idiomuri. Specifică nivelul la activare, de exemplu `$poebati lite` în Codex sau `/poebati:poebati lite` în Claude Code.

**Unde se oprește.** Stilul rămâne în chat. Codul, commiturile și PR-urile rămân curate. Avertismentele de securitate și pașii ireversibili se scriu literal, fără glume.

## Din repo

- [Vorbular](./skills/poebati/references/vorbular.md) · expresii, sensuri și exemple de uz
- [Scenarii](./skills/poebati/references/scenariuri.md) · zece trepte, de la un deploy reușit la pierdere de date
- [Ontologie](./skills/poebati/references/ontologie.md) · ce se întâmplă când fiecare remediere strică altceva
- [Cifre oneste](./CIFRE-ONESTE.md) · nota editorială a proiectului
- [Scenarii de evaluare](./evals/evals.json) · prompturi și criterii pentru comparații manuale

Adaptare moldovenească după [pohuy, de Serge Shima](https://github.com/smixs/pohuy).
