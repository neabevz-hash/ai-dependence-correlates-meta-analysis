"""Update search for the Psychiatry Research revision (deviation D10, 2026-12-14).

The original search (search.py, 16 October 2026) is rerun unchanged into search/runs/<date>/raw/. This script adds,
into the same folder, what reviewer 3 asked for (items 6 and 13):
  scopus           Scopus Search API (title, abstract, keywords): the original dependence and over-reliance phrases,
                   the companion query and the new attachment phrases; Scopus gives no abstracts with our key, so
                   they are taken from OpenAlex by DOI;
  eric             ERIC (education), the same phrase sets;
  *_att            the attachment and emotional-reliance phrases (ATT_PHRASES, with the measurement filter, as for
                   over-reliance) in PubMed, Europe PMC, OpenAlex and Semantic Scholar.
dedup.py then merges the run; update_new.py keeps only records that were not in the 16 October run.

Run (after search.py --date <date>):
  .venv/Scripts/python.exe papers/ai-dependence-correlates/search/search_update.py --date 2026-12-14-update
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("search_v1", HERE / "search.py")
s = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s)

# Attachment and emotional reliance (reviewer 3, items 5 and 13): the dependence words of the original search miss
# attachment scales such as the AI Attachment Scale (Kasturiratna & Hartanto, 2025, 10.1016/j.chbr.2025.100912).
ATT_AI = ["AI", "artificial intelligence", "ChatGPT", "generative AI", "chatbot", "chatbots", "AI chatbot",
          "AI chatbots", "conversational agent", "conversational agents", "conversational AI", "AI companion",
          "AI companions", "social chatbot", "social chatbots", "LLM", "large language model", "large language models",
          "Replika"]
ATT_PHRASES = s._uniq([p for a in ATT_AI for p in (
    f"attachment to {a}", f"{a} attachment", f"emotional attachment to {a}", f"emotional reliance on {a}",
    f"emotional dependence on {a}", f"emotional dependency on {a}", f"{a} emotional dependence")])
PM_ATT = ["attachment", "emotional reliance", "emotional dependence", "emotional dependency"]


def pubmed_att() -> tuple[list[dict], dict]:
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    att = [f'"{a} {d}"[tiab:~3]' for a in s.PM_AI for d in PM_ATT]
    queries = [f"({' OR '.join(ch)}) AND ({s.PM_MEASURE})" for ch in s.chunks(att, 40)]
    ids, meta = [], []
    for query in queries:
        es = s.post(base + "esearch.fcgi", {"db": "pubmed", "term": query, "retmax": 9999, "retmode": "json"}).json()["esearchresult"]
        ids += es["idlist"]
        meta.append({"query": query, "count": int(es["count"]), "warnings": es.get("warninglist")})
        time.sleep(0.4)
    ids = list(dict.fromkeys(ids))
    out = []
    for ch in s.chunks(ids, 200):
        out += s._pubmed_parse(s.post(base + "efetch.fcgi", {"db": "pubmed", "id": ",".join(ch), "retmode": "xml"}).content)
        time.sleep(0.4)
    for r in out:
        r["source"] = "pubmed_att"
    return out, {"queries": meta, "unique_pmids": len(ids)}


def europepmc_att() -> tuple[list[dict], dict]:
    measure = " OR ".join(f"TITLE_ABS:{m}" for m in s.MEASURE)
    queries = [f"({' OR '.join(f'TITLE_ABS:{s.q(p)}' for p in ch)}) AND ({measure})" for ch in s.chunks(ATT_PHRASES, 40)]
    out, seen, meta = [], set(), []
    for query in queries:
        cursor, n, hit = "*", 0, None
        while True:
            d = s.post("https://www.ebi.ac.uk/europepmc/webservices/rest/searchPOST", {
                "query": query, "format": "json", "pageSize": 1000, "cursorMark": cursor, "resultType": "core"}).json()
            hit = d.get("hitCount")
            res = d.get("resultList", {}).get("result", [])
            for it in res:
                key = f"{it.get('source')}:{it.get('id')}"
                n += 1
                if key in seen:
                    continue
                seen.add(key)
                out.append({
                    "source": "europepmc_att", "source_id": key, "pmid": it.get("pmid") or "",
                    "doi": s.norm_doi(it.get("doi")), "title": it.get("title", ""), "abstract": it.get("abstractText", ""),
                    "year": it.get("pubYear", ""),
                    "venue": ((it.get("journalInfo") or {}).get("journal") or {}).get("title")
                    or ((it.get("bookOrReportDetails") or {}).get("publisher")) or "",
                    "first_author": (it.get("authorString") or "").split(",")[0].split(" ")[0],
                    "type": ";".join((it.get("pubTypeList") or {}).get("pubType", [])) + f"|src={it.get('source')}",
                    "language": it.get("language", ""),
                })
            nxt = d.get("nextCursorMark")
            if not res or nxt == cursor or n >= (hit or 0):
                break
            cursor = nxt
        meta.append({"query": query, "count": hit})
        time.sleep(0.5)
    return out, {"queries": meta}


def openalex_att() -> tuple[list[dict], dict]:
    measure = "title_and_abstract.search:" + "|".join(s.q(m) if " " in m or "-" in m else m for m in s.MEASURE)
    filters = ["title_and_abstract.search:" + "|".join(s.q(p) for p in ch) + "," + measure for ch in s.chunks(ATT_PHRASES, 40)]
    out, meta = s._openalex_union(filters, "openalex_att")
    return out, {"filters": meta}


def s2_att() -> tuple[list[dict], dict]:
    """Semantic Scholar bulk search with the attachment phrases; same paging as search.semantic_scholar()."""
    measure = " | ".join(s.q(m) if "-" in m else m for m in s.MEASURE)
    queries = [f"({' | '.join(s.q(p) for p in ch)}) + ({measure})" for ch in s.chunks(ATT_PHRASES, 30)]
    fields = "title,year,externalIds,publicationTypes,venue,abstract,authors"
    out, seen, meta = [], set(), []
    for query in queries:
        token, n = None, 0
        while True:
            params = {"query": query, "fields": fields}
            if token:
                params["token"] = token
            r = None
            for i in range(10):
                r = s.client.get("https://api.semanticscholar.org/graph/v1/paper/search/bulk", params=params)
                if r.status_code == 200:
                    break
                time.sleep(4 * (i + 1))
            if r is None or r.status_code != 200:
                raise RuntimeError(f"S2 failed: {r.status_code if r is not None else None}")
            d = r.json()
            for it in d.get("data", []):
                n += 1
                if it["paperId"] in seen:
                    continue
                seen.add(it["paperId"])
                ext = it.get("externalIds") or {}
                out.append({
                    "source": "s2_att", "source_id": f"S2:{it.get('paperId')}", "pmid": str(ext.get("PubMed") or ""),
                    "doi": s.norm_doi(ext.get("DOI")), "title": it.get("title") or "", "abstract": it.get("abstract") or "",
                    "year": it.get("year"), "venue": it.get("venue") or "",
                    "first_author": ((it.get("authors") or [{}])[0].get("name") or "").split(" ")[-1] if it.get("authors") else "",
                    "type": ";".join(it.get("publicationTypes") or []), "language": "",
                })
            token = d.get("token")
            if not token:
                break
            time.sleep(1.5)
        meta.append({"query": query, "count": n})
        time.sleep(1.5)
    return out, {"queries": meta}


def _openalex_abstracts(dois: list[str]) -> dict[str, dict]:
    """Abstract, language and OpenAlex type for each DOI (Scopus gives none with a plain API key)."""
    found = {}
    for ch in s.chunks([d for d in dois if d], 50):
        d = s.get("https://api.openalex.org/works", {"filter": "doi:" + "|".join(ch), "per_page": 200,
                                                     "api_key": s.ENV["OPENALEX_API_KEY"],
                                                     "select": "doi,abstract_inverted_index,language,type"}).json()
        for w in d["results"]:
            found[s.norm_doi(w.get("doi"))] = {"abstract": s.inv_to_text(w.get("abstract_inverted_index")),
                                               "language": w.get("language") or "", "oa_type": w.get("type") or ""}
        time.sleep(0.2)
    return found


def scopus() -> tuple[list[dict], dict]:
    key = s.ENV["ELSEVIER_API_KEY"]
    tak = lambda ps: "TITLE-ABS-KEY(" + " OR ".join(s.q(p) for p in ps) + ")"  # noqa: E731
    measure = "TITLE-ABS-KEY(" + " OR ".join(s.MEASURE) + ")"
    queries = [tak(ch) for ch in s.chunks(s.DEP_PHRASES, 30)]
    queries += [f"{tak(ch)} AND {measure}" for ch in s.chunks(s.OVR_PHRASES, 30)]
    queries += [f"{tak(ch)} AND {measure}" for ch in s.chunks(ATT_PHRASES, 30)]
    queries.append(tak(s.COMPANION_TERMS) + " AND TITLE-ABS-KEY(" + " OR ".join(s.COMPANION_DEP) + ")")
    out, seen, meta = [], set(), []
    for query in queries:
        start, total = 0, None   # cursor paging needs an institutional token (403); start/count goes to 5,000
        while True:
            d = s.get("https://api.elsevier.com/content/search/scopus",
                      {"query": query, "count": 25, "start": start, "view": "STANDARD"},
                      headers={"X-ELS-APIKey": key, "Accept": "application/json"}).json()["search-results"]
            total = int(d.get("opensearch:totalResults") or 0)
            entries = [e for e in d.get("entry", []) if "error" not in e]
            for e in entries:
                eid = e.get("eid", "")
                if eid in seen:
                    continue
                seen.add(eid)
                out.append({
                    "source": "scopus", "source_id": f"SCOPUS:{eid}", "pmid": e.get("pubmed-id") or "",
                    "doi": s.norm_doi(e.get("prism:doi")), "title": e.get("dc:title") or "", "abstract": "",
                    "year": (e.get("prism:coverDate") or "")[:4], "venue": e.get("prism:publicationName") or "",
                    "first_author": (e.get("dc:creator") or "").split(" ")[0].rstrip(","),
                    "type": e.get("subtypeDescription") or "", "language": "",
                })
            start += len(entries)
            if not entries or start >= min(total, 5000):
                break
            time.sleep(0.3)
        meta.append({"query": query, "count": total, "retrieved": start})
        time.sleep(0.3)
    abstracts = _openalex_abstracts([r["doi"] for r in out])
    for r in out:
        a = abstracts.get(r["doi"])
        if a:
            r["abstract"], r["language"] = a["abstract"], a["language"]
    return out, {"queries": meta, "abstracts_from_openalex": sum(1 for r in out if r["abstract"])}


def eric() -> tuple[list[dict], dict]:
    measure = "(" + " OR ".join(s.MEASURE) + ")"
    queries = [" OR ".join(s.q(p) for p in ch) for ch in s.chunks(s.DEP_PHRASES, 25)]
    queries += [f"({' OR '.join(s.q(p) for p in ch)}) AND {measure}" for ch in s.chunks(s.OVR_PHRASES, 25)]
    queries += [f"({' OR '.join(s.q(p) for p in ch)}) AND {measure}" for ch in s.chunks(ATT_PHRASES, 25)]
    fields = "id,title,description,publicationdateyear,author,source,publicationtype,language,url"
    out, seen, meta = [], set(), []
    for query in queries:
        start, total = 0, None
        while True:
            d = s.get("https://api.ies.ed.gov/eric/", {"search": query, "rows": 2000, "start": start,
                                                       "format": "json", "fields": fields}).json()["response"]
            total = d.get("numFound", 0)
            docs = d.get("docs", [])
            for it in docs:
                if it["id"] in seen:
                    continue
                seen.add(it["id"])
                out.append({
                    "source": "eric", "source_id": f"ERIC:{it['id']}", "pmid": "",
                    "doi": s.norm_doi((it.get("url") or "").replace("http://dx.doi.org/", "") if "doi.org/10." in (it.get("url") or "") else ""),
                    "title": it.get("title") or "", "abstract": it.get("description") or "",
                    "year": it.get("publicationdateyear") or "", "venue": it.get("source") or "",
                    "first_author": ((it.get("author") or [""])[0]).split(",")[0].split(" ")[-1],
                    "type": ";".join(it.get("publicationtype") or []), "language": ";".join(it.get("language") or []),
                })
            start += len(docs)
            if not docs or start >= total:
                break
            time.sleep(0.5)
        meta.append({"query": query, "count": total})
        time.sleep(0.5)
    return out, {"queries": meta}


SOURCES = {"pubmed_att": pubmed_att, "europepmc_att": europepmc_att, "openalex_att": openalex_att, "s2_att": s2_att,
           "scopus": scopus, "eric": eric}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sources", nargs="*", default=list(SOURCES))
    ap.add_argument("--date", required=True)
    a = ap.parse_args()
    run = HERE / "runs" / a.date
    (run / "raw").mkdir(parents=True, exist_ok=True)
    log_path = run / "search_log.json"
    log = json.loads(log_path.read_text(encoding="utf-8")) if log_path.exists() else {}
    log["_update_phrase_sets"] = {"att_phrases": ATT_PHRASES, "pubmed_att_terms": PM_ATT, "deviation": "D10"}
    for name in a.sources:
        t0 = time.time()
        try:
            recs, meta = SOURCES[name]()
        except Exception as e:  # noqa: BLE001
            print(f"{name}: FAILED {e!r}", file=sys.stderr, flush=True)
            log[name] = {"error": repr(e), "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
            log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
            continue
        with (run / "raw" / f"{name}.jsonl").open("w", encoding="utf-8") as f:
            for r in recs:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        log[name] = {"records": len(recs), "meta": meta,
                     "searched_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                     "seconds": round(time.time() - t0, 1)}
        print(f"{name}: {len(recs)} records", flush=True)
        log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
