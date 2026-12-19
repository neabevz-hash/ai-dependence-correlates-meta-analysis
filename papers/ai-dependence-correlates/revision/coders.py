"""Blind packets for the two additional human coders, R2 and R3 (Psychiatry Research revision, deviation D11).

Reviewers 1, 2, 3 and 4 asked for an independent second human reviewer. Two clinical psychology master's students
(R2, R3) repeat R1's human decisions blind: they never see the AI labels or proposals, R1's decisions or each other's
work. Both get the same files in the same seeded random order and work from the top, so whatever they finish is a
random sample of each task; the agreed minimum is all instrument families, 20% of the full texts and samples and
10% of the title/abstract records.

  make  --rater R2         revision/packets/R2/ (git-ignored: it holds the full texts)
        00_ИНСТРУКЦИЯ.md   rules and codebook
        1_types.md         every instrument family: type of the total score and of each subscale (T1-T4)
        2_fulltext_NN.md   every report R1 assessed in full text, and those retrieved for the revision: eligible or not
        3_extract_NN.md    every included sample: the value, n and place of each correlation pair; six AXIS items
        4_tiab_NN.md       every title/abstract record of the original and the update search: + / ? / -1...-6
        texts/             the full texts (PDF, else text) of the reports in 2 and 3
  make2 --rater R2         part 2, added to the same packet and zip (2026-12-17): what was assessed after part 1 was
        00_ИНСТРУКЦИЯ_часть2.md  sent on 2026-12-15. Part-1 files are not touched (checked by md5).
        5_types_new.md     the instrument families added since part 1
        6_fulltext_new_NN.md  the reports R1 assessed in full text since part 1 (update search, reviewer 3, author replies)
        7_extract_new_NN.md   the samples added in the revision (S128...)
        packet_ids.json    (committed) the IDs in part 1 and part 2, for parse
  parsing the filled files and agreement: revision/agreement.py (parse, agree); discussion: revision/discussion.py

Run: .venv/Scripts/python.exe papers/ai-dependence-correlates/revision/coders.py make --rater R2
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import random
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
SEED = 20261214
TIAB_FILE, FT_FILE, EX_FILE = 250, 25, 10


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


screen_md = _load("screen_md", PAPER / "screening" / "screen_md.py")
ft_md = _load("ft_md", PAPER / "fulltext" / "ft_md.py")
types_md = _load("types_md", PAPER / "extraction" / "instrument_types_md.py")

TYPE_GUIDE = types_md.GUIDE.split("**Строка решения:**")[0].replace(
    "Решаете вы; черновик ИИ — над строкой решения.", "Решаете вы сами, по пунктам шкалы.")
AXIS = [("1", "Выборка вероятностная, сплошная или вся когорта — `да`; удобная, онлайн-набор, снежный ком — `нет`"),
        ("2", "Доля ответивших ≥ 60% или проанализированы неответившие"),
        ("3", "У шкалы зависимости от ИИ есть опубликованная валидация (факторная структура и надёжность)"),
        ("4", "Надёжность шкалы зависимости от ИИ в этой выборке ≥ 0,70 (α или ω)"),
        ("5", "Корреляты измерены валидированными методиками"),
        ("6", "Сообщается о проверках внимания или отсеве недобросовестных ответов")]

INSTRUCTION = """# Инструкция для разметчика {rater}

Спасибо, что помогаете. Ваша разметка — независимая вторая и третья оценка в метаанализе «Психологические корреляты зависимости от генеративного ИИ». Её сравнят с решениями автора (κ Коэна и Флейсса), и это войдёт в статью.

## Главные правила

1. **Только сами.** Не спрашивайте ChatGPT, Claude или другие ИИ, подходит ли статья или какой у шкалы тип: тогда это уже не независимая человеческая оценка. Переводчиком (Google Translate, DeepL) для чтения пользоваться можно.
2. **Вслепую.** Не смотрите решения автора и не обсуждайте разметку со вторым разметчиком, пока оба не закончите. Вопросы о правилах — автору, но не о конкретных записях.
3. **Сверху вниз, по порядку.** Записи перемешаны случайно, и у второго разметчика порядок тот же. Не пропускайте записи и не выбирайте «лёгкие»: всё, что сделано подряд от начала файла, — случайная выборка. Если запись не можете решить, ставьте `?` и пишите почему.
4. **Порядок файлов:** `1_types.md` (всё) → `2_fulltext_*` → `3_extract_*` → `4_tiab_*`. Минимум: все типы шкал, первые 20% полных текстов и выборок (файлы 2 и 3), первые 10% аннотаций (файлы 4). Сделаете больше — лучше.
5. **Сначала проба.** Первые записи каждого вида — проба: 3 шкалы в `1_types.md`, 3 отчёта в `2_fulltext_01.md`, 2 выборки в `3_extract_01.md`, 10 записей в `4_tiab_01.md`. Разметьте их и разберите с автором, чтобы одинаково понимать критерии; в подсчёт согласия они не идут. Остальное — уже без обсуждения.
6. Код пишется в строку **Решение:** (или **Тип —** …) после двоеточия. После кода можно оставить заметку. Строки не удаляйте, файлы не переименовывайте, кроме добавления своей метки, если просит автор.

## Что включаем (критерии отбора)

Количественное исследование людей, где:
- **зависимость от генеративного или диалогового ИИ** (ChatGPT, чат-боты, ИИ-компаньоны, «ИИ-инструменты») измерена шкалой или подшкалой: зависимость, аддикция, проблемное или компульсивное использование, over-reliance, эмоциональная зависимость. Шкала может быть авторской; одиночный вопрос подходит, только если он прямо про зависимость или невозможность остановиться;
- есть **корреляция нулевого порядка** (r Пирсона, ρ Спирмена, латентная r, β единственного предиктора, переводимые OR или d) между этой мерой и **хотя бы одним нашим коррелятом**.

**Наши корреляты.** Первичные: депрессия, тревожность (общая), стресс (воспринимаемый, не учебный), одиночество, социальная тревожность, самооценка, прокрастинация. Вторичные: дистресс, благополучие и удовлетворённость жизнью, самоэффективность (общая и учебная), самоконтроль, импульсивность, FoMO, проблемное использование смартфона, интернета, соцсетей, Большая пятёрка, тревожная и избегающая привязанность, склонность к скуке, осознанность, качество сна, учебный стресс, мотивы бегства (эскапизм), социальная поддержка, тревога перед ИИ.

**Не включаем:** обзоры, теоретические работы, протоколы, качественные исследования; только частота использования, принятие, доверие, ИИ-грамотность, технострес или страх ИИ без меры зависимости; over-reliance только как поведение в эксперименте; ИИ, который лечит или выявляет зависимость; социальные роботы; «dependence» в другом смысле; только многомерные коэффициенты (пути SEM, β с несколькими предикторами, частные корреляции).

## Типы шкал зависимости от ИИ

{type_guide}

## Шесть пунктов AXIS (риск систематической ошибки)

Ответ на каждый: `да`, `нет` или `неясно`.

{axis}
"""


def one(t) -> str:
    return re.sub(r"\s+", " ", str(t or "")).strip()


def text_file(rid: str) -> Path | None:
    tr = PAPER / "fulltext" / "transcriptions" / f"{rid}.txt"   # scanned report without a text layer (D12)
    if tr.exists():
        return tr
    for d, ext in (("pdf", "pdf"), ("manual", "pdf"), ("manual", "docx"), ("text", "txt")):
        p = PAPER / "fulltext" / d / f"{rid}.{ext}"
        if p.exists():
            return p
    return None


def shuffled(xs: list, salt: str) -> list:
    xs = list(xs)
    random.Random(f"{SEED}-{salt}").shuffle(xs)
    return xs


def records() -> dict[str, dict]:
    out = {}
    for run in ("2026-10-16", "2026-10-17-citations", "2026-12-14-update-new"):   # update search, R7001... (D10)
        for line in (PAPER / "search" / "runs" / run / "records_unique.jsonl").open(encoding="utf-8"):
            r = json.loads(line)
            out[r["rec_id"]] = r
    return out


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def make_types(out: Path, rater: str, only: set | None = None, fname: str = "1_types.md", salt: str = "types") -> int:
    fam = types_md.mentions()
    if only is not None:
        fam = {k: v for k, v in fam.items() if k in only}
    parts = defaultdict(list)
    for r in csv.DictReader((PAPER / "extraction" / "instruments.csv").open(encoding="utf-8")):
        if r["part"] != "total":
            parts[r["family"]].append(r["part"])
    blocks = []
    for n, fid in enumerate(shuffled(sorted(fam), salt), 1):
        ms = fam[fid]
        items = []
        for m in sorted(ms, key=lambda m: -int(m["n_items_printed"] or 0)):
            for x in (m["items"].split(" || ") if m["items"] else []):
                if x and x not in items:
                    items.append(x)
        names = {m["name"] for m in ms}
        lines = ["---", "", f"### {n} · {fid}", "", f"**{one(ms[0]['name'])}**"
                 + (f" (и ещё {len(names) - 1} вариантов названия)" if len(names) > 1 else ""), "",
                 f"- Используется в отчётах: {len(ms)}",
                 f"- Источник шкалы: {one(ms[0]['source_citation'])[:250]}",
                 f"- Пунктов: {' / '.join(sorted({one(m['n_items']) for m in ms}))}; подшкалы по отчётам: "
                 f"{one(max((m['subscales'] for m in ms), key=len))[:300] or 'нет'}"]
        if items:
            lines.append(f"- Пункты ({len(items)}" + (", показаны первые 15" if len(items) > 15 else "") + "):")
            lines += [f"  - {one(x)}" for x in items[:15]]
        else:
            lines.append("- Пунктов нет ни в одном отчёте: судите по описанию; если судить не по чему — T4")
        lines += ["", "**Тип — сумма:** "]
        lines += [f"**Тип — подшкала «{p}»:** " for p in parts.get(fid, [])]
        lines.append("")
        blocks.append("\n".join(lines))
    title = "Типы шкал" if only is None else "Типы шкал, часть 2 (новые шкалы)"
    head = (f"# {title} — разметчик {rater}\n\n{TYPE_GUIDE}\n"
            "Впишите тип (`T1`, `T2`, `T3` или `T4`) после двоеточия в каждой строке «Тип —». "
            "Подшкалы перечислены те, для которых в исследованиях есть отдельные корреляции.\n\n")
    write(out / fname, head + "\n".join(blocks))
    return len(blocks)


def make_fulltext(out: Path, rater: str, recs: dict, texts: set, only: set | None = None,
                  prefix: str = "2_fulltext", salt: str = "fulltext") -> int:
    if only is None:
        rows = [r for f in ("ft_R1.csv", "ft_R1_chase.csv")
                for r in csv.DictReader((PAPER / "fulltext" / "decisions" / f).open(encoding="utf-8-sig"))
                if r["decision"] in ("eligible", "not_eligible")]
        # reports retrieved for the revision (D12): blind coding does not wait for R1's decisions
        new = {json.loads(l)["conv_id"] for f in ("ft_revision_2026-12-15.jsonl",)
               for l in (PAPER / "fulltext" / "llm" / f).open(encoding="utf-8") if l.strip()}
        only = {r["rec_id"] for r in rows} | new
    ids = shuffled(sorted(only), salt)
    reasons = "\n".join(f"| `-{d}` | не подходит: {t} |" for d, (_, t) in ft_md.REASONS.items())
    guide = ("**Как размечать.** Откройте полный текст (файл в папке `texts/`) и впишите код в строку **Решение:**.\n\n"
             "| Код | Что значит |\n| --- | --- |\n"
             "| `+` | подходит: есть мера зависимости от ИИ, наш коррелят и корреляция нулевого порядка между ними |\n"
             f"{reasons}\n| `?` | не могу решить — напишите почему |\n\n"
             "Таблица корреляций часто в конце статьи или в приложении. Здесь решаем только «подходит / нет» и причину.\n")
    for part, start in enumerate(range(0, len(ids), FT_FILE), 1):
        blocks = []
        for i, rid in enumerate(ids[start:start + FT_FILE], start + 1):
            rec, tf = recs[rid], text_file(rid)
            texts.add(rid)
            blocks.append("\n".join([
                "---", "", f"### {i} · {rid}", "", f"**{one(rec['title'])}**", "",
                " · ".join(x for x in [str(rec.get('year') or ''), one(rec.get('venue'))] if x), "",
                f"Текст: `texts/{tf.name}`" + (f" · онлайн: https://doi.org/{rec['doi']}" if rec.get("doi") else ""), "",
                "**Решение:** ", ""]))
        head = (f"# Полные тексты{' (новые)' if prefix != '2_fulltext' else ''}, часть {part} — разметчик {rater}\n\nОтчёты {start + 1}–{min(start + FT_FILE, len(ids))} "
                f"из {len(ids)} (порядок случайный, у второго разметчика тот же).\n\n{guide}\n")
        write(out / f"{prefix}_{part:02d}.md", head + "\n".join(blocks))
    return len(ids)


def make_extract(out: Path, rater: str, recs: dict, texts: set, only: set | None = None,
                 prefix: str = "3_extract", salt: str = "extract") -> int:
    samples = [s for s in csv.DictReader((PAPER / "forms" / "samples.csv").open(encoding="utf-8-sig"))
               if only is None or s["sample_id"] in only]
    pairs = defaultdict(list)
    for e in csv.DictReader((PAPER / "forms" / "effects.csv").open(encoding="utf-8-sig")):
        key = (one(e["exposure_family"]), one(e["exposure_part"]), one(e["correlate_construct"]),
               one(e["correlate_instrument"]), one(e["wave"]))
        if key not in pairs[e["sample_id"]]:
            pairs[e["sample_id"]].append(key)
    names = {f: one(ms[0]["name"]) for f, ms in types_md.mentions().items()}
    order = shuffled(sorted(s["sample_id"] for s in samples), salt)
    by_id = {s["sample_id"]: s for s in samples}
    axis = "\n".join(f"**AXIS {k}:** " for k, _ in AXIS)
    guide = ("**Как размечать.** Для каждой выборки откройте отчёт(ы). Для каждой пары «шкала зависимости × коррелят» "
             "найдите корреляцию нулевого порядка и впишите: значение как напечатано (с минусом), тип (`r`, `rho`, "
             "`латентная`, `beta`), n этой корреляции и где нашли (таблица, страница). Нет такой корреляции — `нет`. "
             "Если видите корреляцию шкалы зависимости с нашим коррелятом, которой нет в списке, — допишите в «Пропущено». "
             "Затем шесть пунктов AXIS по этой выборке: `да` / `нет` / `неясно` (определения — в инструкции).\n")
    for part, start in enumerate(range(0, len(order), EX_FILE), 1):
        blocks = []
        for i, sid in enumerate(order[start:start + EX_FILE], start + 1):
            s = by_id[sid]
            rids = [r.strip() for r in s["report_ids"].replace(",", ";").split(";") if r.strip()]
            texts.update(rids)
            lines = ["---", "", f"### {i} · {sid}", "",
                     f"**{one(recs[rids[0]]['title']) if rids and rids[0] in recs else ''}**", "",
                     "Тексты: " + ", ".join(f"`texts/{text_file(r).name}`" for r in rids if text_file(r)), "",
                     f"Выборка (как описана в отчёте): {one(s['population'])}; страна {one(s['country'])}", ""]
            if pairs[sid]:
                for k, (fam, partname, corr, instr, wave) in enumerate(pairs[sid], 1):
                    w = f", волна {wave}" if wave and wave not in ("1", "NA") else ""
                    scale = names.get(fam) or ("шкала, описанная в отчёте" if fam.startswith("ADHOC") else fam)
                    part_txt = "сумма" if partname == "total" else f"подшкала «{partname}»"
                    lines.append(f"- **Пара {k}:** {scale} [{fam}], {part_txt} × {corr} ({instr}{w}) → значение: ; тип: ; n: ; где: ")
            else:
                lines.append("- Пар из списка нет: проверьте, есть ли в отчёте корреляция шкалы зависимости с нашим коррелятом.")
            lines += ["- **Пропущено:** ", "", axis, ""]
            blocks.append("\n".join(lines))
        head = (f"# Выписывание и AXIS{' (новые выборки)' if prefix != '3_extract' else ''}, часть {part} — разметчик {rater}\n\nВыборки {start + 1}–"
                f"{min(start + EX_FILE, len(order))} из {len(order)}.\n\n{guide}\n")
        write(out / f"{prefix}_{part:02d}.md", head + "\n".join(blocks))
    return len(order)


def make_tiab(out: Path, rater: str) -> int:
    rows = [r for run in ("2026-10-16", "2026-12-14-update")   # with the update search (D10)
            for r in csv.DictReader((PAPER / "search" / "runs" / run / "screening.csv").open(encoding="utf-8-sig"))]
    order = shuffled([r["rec_id"] for r in rows], "tiab")
    by_id = {r["rec_id"]: r for r in rows}
    guide = screen_md.GUIDE.format(reasons=screen_md.reasons_rows())
    for part, start in enumerate(range(0, len(order), TIAB_FILE), 1):
        blocks = []
        for i, rid in enumerate(order[start:start + TIAB_FILE], start + 1):
            r = by_id[rid]
            meta = " · ".join(x for x in [str(r.get("year") or ""), one(r.get("venue")),
                                          screen_md.tidy_types(r.get("types")), one(r.get("language"))] if x)
            blocks.append("\n".join([
                "---", "", f"### {i} · {rid}", "", f"**{one(r['title'])}**", "", meta, "",
                one(r.get("abstract")) or "_(аннотации нет)_", "",
                f"Ссылка: {r.get('link') or ''}", "", "**Решение:** ", ""]))
        head = (f"# Отбор по названию и аннотации, часть {part} — разметчик {rater}\n\nЗаписи {start + 1}–"
                f"{min(start + TIAB_FILE, len(order))} из {len(order)}.\n\n{guide}\n")
        write(out / f"4_tiab_{part:02d}.md", head + "\n".join(blocks))
    return len(order)


def make(a) -> None:
    out = HERE / "packets" / a.rater
    if out.exists():
        if not a.force:
            sys.exit(f"{out} exists (use --force to rebuild an untouched packet)")
        shutil.rmtree(out)
    (out / "texts").mkdir(parents=True)
    recs = records()
    axis = "\n".join(f"{k}. {t}" for k, t in AXIS)
    write(out / "00_ИНСТРУКЦИЯ.md", INSTRUCTION.format(rater=a.rater, type_guide=TYPE_GUIDE.split("\n", 2)[2].strip(), axis=axis))
    texts: set[str] = set()
    n = {"types": make_types(out, a.rater), "fulltext": make_fulltext(out, a.rater, recs, texts),
         "extract": make_extract(out, a.rater, recs, texts), "tiab": make_tiab(out, a.rater)}
    copied = 0
    for rid in sorted(texts):
        tf = text_file(rid)
        if tf:
            shutil.copy2(tf, out / "texts" / tf.name)
            copied += 1
    n["texts"] = copied
    print(json.dumps({"packet": str(out), **n}, ensure_ascii=False))


INSTRUCTION2 = """# Часть 2 — разметчик {rater}

Это продолжение той же работы. В архиве всё, что было в части 1 (файлы 1–4 и `00_ИНСТРУКЦИЯ.md` **те же, байт в байт**), плюс новое:

| Файл | Что | Сколько |
| --- | --- | --- |
| `5_types_new.md` | новые шкалы зависимости от ИИ | {types} |
| `6_fulltext_new_*.md` | новые полные тексты: обновлённый поиск, работы, названные рецензентом, ответы авторов | {fulltext} |
| `7_extract_new_*.md` | новые выборки: выписывание и AXIS | {extract} |
| `texts/` | полные тексты, к старым добавлены новые | |

**Ваши заполненные файлы не заменяйте.** Распакуйте архив в новую папку и перенесите в рабочую только файлы 5, 6, 7 и содержимое `texts/`. Если распаковываете прямо в рабочую папку, на вопрос Windows о замене файлов отвечайте «Пропустить».

Правила те же, что в `00_ИНСТРУКЦИЯ.md`: сами, вслепую, сверху вниз, без пропусков, `?` с пояснением. Пробных записей в части 2 нет. Порядок: закончите то, что делаете в части 1, затем 5 → 6 → 7.
"""


def part1_ids(out: Path) -> dict:
    """IDs in the part-1 files of a packet (as sent on 2026-12-15), read from the files themselves."""
    def ids(pattern: str, rx: str) -> list[str]:
        return [m for f in sorted(out.glob(pattern)) for m in re.findall(rx, f.read_text(encoding="utf-8"), re.M)]
    return {"types": ids("1_types.md", r"^### \d+ · (\S+)$"), "fulltext": ids("2_fulltext_*.md", r"^### \d+ · (R\d+)$"),
            "extract": ids("3_extract_*.md", r"^### \d+ · (S\d+)$"), "tiab": ids("4_tiab_*.md", r"^### \d+ · (R\d+)$")}


def md5(p: Path) -> str:
    import hashlib
    return hashlib.md5(p.read_bytes()).hexdigest()


def make2(a) -> None:
    out = HERE / "packets" / a.rater
    if (out / "5_types_new.md").exists() and not a.force:
        sys.exit(f"part 2 already in {out} (use --force to rebuild it)")
    part1 = lambda: {p.name: md5(p) for p in out.glob("*.md") if p.name[0] in "01234" and "часть2" not in p.name}
    before = part1()
    old_texts = {p.name for p in (out / "texts").iterdir()}
    ids_path = HERE / "packet_ids.json"
    ids = json.loads(ids_path.read_text(encoding="utf-8")) if ids_path.exists() else {"part1": part1_ids(out)}
    p1 = {k: set(v) for k, v in ids["part1"].items()}
    ft_now = {r["rec_id"] for f in sorted((PAPER / "fulltext" / "decisions").glob("ft_R1*.csv"))
              for r in csv.DictReader(f.open(encoding="utf-8-sig")) if r["decision"] in ("eligible", "not_eligible")}
    fam_now = set(types_md.mentions())
    ex_now = {s["sample_id"] for s in csv.DictReader((PAPER / "forms" / "samples.csv").open(encoding="utf-8-sig"))}
    new = {"types": fam_now - p1["types"], "fulltext": ft_now - p1["fulltext"], "extract": ex_now - p1["extract"]}
    for f in out.glob("[567]_*.md"):
        f.unlink()
    recs = records()
    texts: set[str] = set()
    n = {"types": make_types(out, a.rater, new["types"], "5_types_new.md", "types-2"),
         "fulltext": make_fulltext(out, a.rater, recs, texts, new["fulltext"], "6_fulltext_new", "fulltext-2"),
         "extract": make_extract(out, a.rater, recs, texts, new["extract"], "7_extract_new", "extract-2")}
    write(out / "00_ИНСТРУКЦИЯ_часть2.md", INSTRUCTION2.format(rater=a.rater, **n))
    added = missing = 0
    for rid in sorted(texts):
        tf = text_file(rid)
        if not tf:
            missing += 1
        elif tf.name not in old_texts:
            shutil.copy2(tf, out / "texts" / tf.name)
            added += 1
    after = part1()
    if after != before:
        sys.exit("part-1 files changed: " + ", ".join(sorted(k for k in before if before[k] != after.get(k))))
    ids["part2"] = {k: sorted(v) for k, v in new.items()}
    ids_path.write_text(json.dumps({"part1": {k: v for k, v in ids["part1"].items()}, "part2": ids["part2"]},
                                   ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"packet": str(out), **n, "texts_added": added, "texts_missing": missing,
                      "part1_unchanged": len(before)}, ensure_ascii=False))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--rater", required=True, choices=["R2", "R3"])
    m.add_argument("--force", action="store_true")
    m2 = sub.add_parser("make2")
    m2.add_argument("--rater", required=True, choices=["R2", "R3"])
    m2.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if a.cmd == "make":
        make(a)
    elif a.cmd == "make2":
        make2(a)


if __name__ == "__main__":
    main()
