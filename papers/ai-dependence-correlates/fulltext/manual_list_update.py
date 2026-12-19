"""Manual-download list for the update search (D10, D12): records R1 labelled "include" at title/abstract
(screening/decisions/verify_R1_2026-12-14-update.csv) that the script could not retrieve. Open copies (Unpaywall or
OpenAlex) come first; closed ones are listed apart. "Unsure" records are not pursued by hand (R1's decision, 2026-12-15).

Run: .venv/Scripts/python.exe -I papers/ai-dependence-correlates/fulltext/manual_list_update.py
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parents[1]
EMAIL = "mrexert@gmail.com"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    env = {l.split("=", 1)[0].strip(): l.split("=", 1)[1].strip()
           for l in (ROOT / ".env").read_text(encoding="utf-8").splitlines() if "=" in l and not l.startswith("#")}
    recs = {json.loads(l)["rec_id"]: json.loads(l)
            for l in (PAPER / "search" / "runs" / "2026-12-14-update-new" / "records_unique.jsonl").open(encoding="utf-8")}
    st = {r["rec_id"]: r["status"] for r in csv.DictReader((HERE / "retrieval_log.csv").open(encoding="utf-8-sig"))}
    v = list(csv.DictReader((PAPER / "screening" / "decisions" / "verify_R1_2026-12-14-update.csv").open(encoding="utf-8-sig")))
    have = {p.stem for p in (HERE / "manual").glob("R*")}
    ids = [x["rec_id"] for x in v if x["decision"] == "include" and st.get(x["rec_id"]) != "retrieved" and x["rec_id"] not in have]
    c = httpx.Client(timeout=30, follow_redirects=True)
    rows = []
    for k in ids:
        r = recs[k]
        doi, link, oa = r.get("doi") or "", "", False
        if doi:
            u = c.get(f"https://api.unpaywall.org/v2/{doi}", params={"email": EMAIL})
            if u.status_code == 200 and u.json().get("is_oa"):
                b = u.json().get("best_oa_location") or {}
                link, oa = b.get("url_for_landing_page") or b.get("url") or "", True
            if not oa:
                w = c.get(f"https://api.openalex.org/works/doi:{doi}", params={"select": "open_access,best_oa_location",
                                                                               "api_key": env.get("OPENALEX_API_KEY", "")})
                if w.status_code == 200 and (w.json().get("open_access") or {}).get("is_oa"):
                    b = w.json().get("best_oa_location") or {}
                    link, oa = b.get("landing_page_url") or b.get("pdf_url") or "", True
        rows.append({"rec": k, "oa": oa, "year": r.get("year"), "title": (r.get("title") or "")[:110],
                     "link": link or (f"https://doi.org/{doi}" if doi else r.get("link") or "")})
    rows.sort(key=lambda x: (not x["oa"], x["rec"]))
    lines = ["# Новые записи (обновлённый поиск): ручное скачивание", "",
             "Только записи с вашей меткой «включить», которые скрипт не скачал. Сначала открытые (сайты не отдают их программе), "
             "потом закрытые — их можно попробовать, но без гарантии. Сохраняйте в `fulltext/manual/` под именем из таблицы.", "",
             "| # | Доступ | Файл | Год | Название | Ссылка |", "| --- | --- | --- | --- | --- | --- |"]
    for n, x in enumerate(rows, 1):
        lines.append(f"| {n} | {'открыт' if x['oa'] else 'закрыт'} | `{x['rec']}.pdf` | {x['year']} | {x['title']} | "
                     + (f"[открыть]({x['link']})" if x["link"] else "—") + " |")
    (HERE / "MANUAL_PDFS_update.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"listed": len(rows), "open": sum(x["oa"] for x in rows)}))


if __name__ == "__main__":
    main()
