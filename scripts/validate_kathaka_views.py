#!/usr/bin/env python3
"""Verify pinned index coverage, revisions and lossless Kāṭhaka source spans."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def need(ok, message):
    if not ok:
        raise ValueError(message)


def validate_kathaka_views(root=ROOT):
    root = Path(root)
    m = json.loads((root/'data/kathaka-witness.json').read_text())
    index_raw = (root/m['index']['path']).read_bytes()
    need(hashlib.sha256(index_raw).hexdigest() == m['index']['sha256'],'Changed Kāṭhaka index')
    index = json.loads(index_raw)['query']['pages'][str(m['index']['page_id'])]
    rev = index['revisions'][0]
    need(rev['revid'] == m['index']['revision_id'],'Changed Kāṭhaka index revision')
    titles = [index['title'] + s.strip() for s in re.findall(r'\[\[(/[^]|]+)',rev['slots']['main']['*'])]
    need(len(titles) == len(set(titles)) == 53,'Unexpected pinned index inventory')
    need([p['requested_title'] for p in m['pages']] == titles,'Index-linked page missing or reordered')
    rows=[json.loads(s) for s in (root/'corpus/source-views/kathaka-source-views.jsonl').read_text().splitlines()]
    report=json.loads((root/'data/kathaka-source-audit.json').read_text())
    audits={a['view_id']:a for a in report['views']}
    need(len(rows)==len({r['id'] for r in rows})==len(audits)==53,'Duplicate or missing view')
    chars=0
    for row,page in zip(rows,m['pages']):
        raw=(root/page['path']).read_bytes()
        need(len(raw)==page['bytes'] and hashlib.sha256(raw).hexdigest()==page['sha256']==row['source_sha256'],'Changed acquired bytes')
        revision=json.loads(raw)['query']['pages'][str(page['page_id'])]['revisions'][0]
        need(revision['revid']==page['revision_id']==row['source_revision_id'],'Pinned source revision differs')
        source=revision['slots']['main']['*']
        need(hashlib.sha256(source.encode()).hexdigest()==page['content_sha256'],'Changed wiki source')
        need('चरक' in source,'Missing internal Charaka source marker')
        a,b=row['source_span']['start'],row['source_span']['end']
        need(0<=a<b<=len(source) and row['source_text']==source[a:b],'Selected source body changed')
        openings=list(re.finditer(r'<poem\b[^>]*>',source,re.I))
        closings=list(re.finditer(r'</poem\s*>',source,re.I))
        need(a==openings[0].end() and b==closings[-1].start(),'Poem source boundary omitted')
        context=row['related_source_material']
        need(context[0]['text']+row['source_text']+context[1]['text']==source,'Full source cannot be reconstructed')
        for key in ('work_id','source_id','license','license_url'):
            need(row[key]==m[key],'Wrong identity or licence')
        need(row['source_page_id']==page['page_id'] and row['source_url']==page['url'],'Wrong attribution')
        need(row['counts_as_read'] is False and row['counts_as_structured_passage'] is False and row['independently_reviewed'] is False,'View invents study')
        need(row['unit_kind']=='whole_source_view_not_canonical_passage','Page promoted to verse')
        audit=audits[row['id']]
        cursor=0
        for part in audit['partition']:
            need(part['start']==cursor<part['end']<=len(source),'Partition gap or overlap')
            need(part['sha256']==hashlib.sha256(source[part['start']:part['end']].encode()).hexdigest(),'Changed audited part')
            cursor=part['end']
        need(cursor==len(source) and audit['source_chars']==len(source),'Source ending omitted')
        need(audit['source_projection_sha256']==page['content_sha256'],'Source audit hash differs')
        chars+=len(source)
    need(Counter(r['source_section'] for r in rows)=={'sthanaka':40,'vacana':13},'Section families conflated')
    for section,count in (('sthanaka',40),('vacana',13)):
        need([r['source_section_number'] for r in rows if r['source_section']==section]==list(range(1,count+1)),'Section numbering gap')
    need(report['source_pages']==53 and report['structured_passages_added']==report['reading_records_added']==0,'Stale view totals')
    return {'source_pages':53,'sthanaka_sections':40,'asvamedha_vacana_sections':13,
            'audited_source_characters':chars,'structured_passages_added':0,'reading_records_added':0}


if __name__=='__main__':
    print(json.dumps(validate_kathaka_views(),indent=2))
