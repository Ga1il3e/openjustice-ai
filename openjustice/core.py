import re
from urllib.parse import urlsplit

OFFICIAL_HOSTS = {'www.legifrance.gouv.fr', 'legifrance.gouv.fr', 'www.courdecassation.fr', 'www.service-public.gouv.fr', 'www.service-public.fr', 'www.conseil-constitutionnel.fr'}

def normalize(text):
    return re.sub(r'\s+', ' ', text).strip()

def verify(document):
    """Check supplied evidence. No network retrieval or authenticity guarantees."""
    sources = document['sources']
    claims = document['claims']
    if not isinstance(sources, list) or not isinstance(claims, list):
        raise ValueError('sources and claims must be lists')
    index = {}
    for source in sources:
        sid = source['id']
        if not isinstance(sid, str) or not sid.strip() or sid in index:
            raise ValueError('source IDs must be unique nonempty strings')
        index[sid] = source
    results = []
    for claim in claims:
        errors = []
        citations = claim['citations']
        if not isinstance(citations, list) or not citations:
            errors.append('missing citations')
            citations = []
        for citation in citations:
            source = index.get(citation['source_id'])
            if source is None:
                errors.append('unknown source')
                continue
            url = urlsplit(source['url'])
            if url.scheme != 'https' or url.hostname not in OFFICIAL_HOSTS or url.username or url.password or url.port not in (None, 443):
                errors.append('URL outside configured official-host policy')
            quote = normalize(citation['quote'])
            if not quote or quote not in normalize(source['text']):
                errors.append('quotation missing from supplied source text')
        if not normalize(claim['text']):
            errors.append('empty claim')
        results.append({'claim': claim['text'], 'status': 'failed' if errors else 'evidence_matched', 'errors': errors})
    return {'status': 'review_required' if results and all(r['status']=='evidence_matched' for r in results) else 'blocked', 'claims': results, 'publication_authorized': False, 'limitations': 'Supplied text is not authenticated. No legal entailment, currency or applicability check. Human review required.'}
