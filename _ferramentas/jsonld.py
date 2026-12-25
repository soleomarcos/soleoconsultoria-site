# -*- coding: utf-8 -*-
"""Confere os dados estruturados (JSON-LD) de uma página: leitura, propriedade repetida, campos que o Google
exige, datas, trilha, perguntas visíveis na página e endereços internos. Usado pelo qa_estatico.
json.loads sozinho aceita chave repetida; o Search Console não ("Propriedade única duplicada", 24/12/2026)."""
import html, json, re

S = "https://www.soleoconsultoria.com.br"
ARTIGO = "headline image datePublished dateModified author publisher"
EXIGE = {k: v.split() for k, v in {
    "Article": ARTIGO, "NewsArticle": ARTIGO, "BlogPosting": ARTIGO, "FAQPage": "mainEntity", "Question": "name acceptedAnswer",
    "Answer": "text", "BreadcrumbList": "itemListElement", "ListItem": "position", "ProfilePage": "mainEntity",
    "Event": "name startDate location", "EducationEvent": "name startDate location", "Dataset": "name description",
    "Organization": "name url", "Person": "name", "VideoObject": "name thumbnailUrl uploadDate",
    # LocalBusiness e ProfessionalService pedem endereço físico; sem ele, usar Organization
    "LocalBusiness": "name address", "ProfessionalService": "name address",
}.items()}
DATA = re.compile(r"\d{4}-\d\d-\d\d(T\d\d:\d\d(:\d\d)?([+-]\d\d:\d\d|Z))?$")


def corpo(sem_script):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", sem_script)))


def _sem_repetida(pares):
    ks = [k for k, _ in pares]
    rep = sorted({k for k in ks if ks.count(k) > 1})
    if rep:
        raise ValueError("propriedade repetida: " + ", ".join(rep))
    return dict(pares)


def confere(t, visivel, raiz):
    """Lista de problemas; visivel = texto da página (None pula a conferência das perguntas)."""
    err, topo = [], []
    blocos = re.findall(r"<script\b[^>]*application/ld\+json[^>]*>(.*?)</script>", t, re.S | re.I)
    if len(blocos) != len(re.findall(r"application/ld\+json", t)):
        err.append("JSON-LD sem fechamento")

    def anda(o, no_topo, dentro):
        if isinstance(o, list):
            for x in o:
                anda(x, no_topo, dentro)
        elif isinstance(o, str):
            if o.startswith(S):
                u = re.split(r"[?#]", o[len(S):])[0] or "/"
                p = raiz / u.lstrip("/")
                if not (p / "index.html" if u.endswith("/") else p).exists():
                    err.append(f"JSON-LD aponta para endereço inexistente {o}")
        elif isinstance(o, dict):
            tipos = o.get("@type", [])
            tipos = tipos if isinstance(tipos, list) else [tipos]
            if no_topo:
                topo.extend(tipos)
            for y in tipos:
                # resumo dentro de uma lista (hasPart) não precisa de todos os campos do artigo
                falta = [] if dentro == "hasPart" else [k for k in EXIGE.get(y, []) if not o.get(k)]
                if falta and not (y == "Organization" and "@id" in o and "name" in o):
                    err.append(f"JSON-LD {y} sem {', '.join(falta)}")
            for k in ("datePublished", "dateModified", "startDate", "endDate", "uploadDate"):
                if k in o and not DATA.match(str(o[k])):
                    err.append(f"JSON-LD {k} fora do padrão: {o[k]}")
            if "BreadcrumbList" in tipos:
                its = o.get("itemListElement", [])
                if [x.get("position") for x in its] != list(range(1, len(its) + 1)) or any(not x.get("name") for x in its) or any(not x.get("item") for x in its[:-1]):
                    err.append("JSON-LD trilha incompleta ou fora de ordem")
            if "Question" in tipos and visivel is not None:
                for v in (o.get("name", ""), (o.get("acceptedAnswer") or {}).get("text", "")):
                    if corpo(v).strip()[:60] not in visivel:
                        err.append(f"JSON-LD com pergunta ou resposta que não está na página: {v[:60]}")
            for k, v in o.items():
                anda(v, k == "@graph", k)

    for j in blocos:
        try:
            anda(json.loads(j, object_pairs_hook=_sem_repetida), True, "")
        except ValueError as x:
            err.append(f"JSON-LD inválido: {x}")
    err += [f"JSON-LD {y} repetido na página" for y in ("FAQPage", "BreadcrumbList", "Article", "NewsArticle") if topo.count(y) > 1]
    return err
