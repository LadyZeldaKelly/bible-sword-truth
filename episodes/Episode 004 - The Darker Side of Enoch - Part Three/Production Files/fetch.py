"""Parse a creative_get_flow_run_status result file; map session→code via stageD-jobs.tsv; print 'CODE URL' for completed, and status of others."""
import json,sys
jobs={l.split()[2]:l.split()[0] for l in open('stageD-jobs.tsv') if l.strip() and not l.startswith('#')}
txt=open(sys.argv[1]).read()
# result files may be a JSON object or a list of text blocks
try: d=json.loads(txt)
except Exception:
    d=json.loads(json.loads(txt)[0]['text'])
gens=d['generations']
# generation ids don't carry session; content_url does
for g in gens:
    u=g.get('content_url','')
    sess=[s for s in jobs if s in u]
    code=jobs[sess[0]] if sess else '?'
    if g['status']=='completed': print(code,u)
    else: print('#',g['status'],g['id'],g.get('error_message',''),file=sys.stderr)
