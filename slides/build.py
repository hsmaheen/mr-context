"""Run from repository root with a Reveal.js distribution directory."""
from pathlib import Path
from html import escape
import sys

vendor = Path(sys.argv[1])
pages = []
def slide(topic, title, body, dark=False):
    n = len(pages)+1
    pages.append(f'''<section class="{'dark' if dark else 'light'}">
    <header>MR CONTEXT &nbsp; / &nbsp; {topic.upper()} <span>{n:02}</span></header>
    <h2>{title}</h2>{body}</section>''')

def rows(*items):
    return '<div class="rows">'+''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in items)+'</div>'

def note(s):
    return f'<aside>{s}</aside>'

def diagram(key,title,desc,body):
    return f'''<svg viewBox="0 0 1120 325" role="img" aria-labelledby="{key}-title {key}-desc">
    <title id="{key}-title">{title}</title><desc id="{key}-desc">{desc}</desc>
    <defs><marker id="{key}-tip" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="var(--accent)"/></marker></defs>
    {body.replace('TIP', key+'-tip')}</svg>'''

def node(x,y,w,a,b):
    return f'''<g transform="translate({x},{y})"><rect width="{w}" height="94" rx="5"/>
    <text x="{w/2}" y="38">{a}</text><text class="sub" x="{w/2}" y="70">{b}</text></g>'''

def line(d):
    return f'<path class="edge" d="{d}" marker-end="url(#TIP)"/>'

def flow(key,labels,roles):
    body=''
    for i,(a,b) in enumerate(labels):
        x=5+289*i
        body+=node(x,115,242,a,b)+f'<text class="role" x="{x+121}" y="83">{roles[i]}</text>'
        if i<3:
            body+=line(f'M{x+242} 162h41')
    body+=line('M993 209v65H415v-59')+'<text class="sub" x="700" y="307">Material change → reconfirm scope</text>'
    return diagram(key,'From planning to review','The developer confirms intent before implementation. Review can reopen scope.',body)

slide('Design proposal','Review the change<br>against <em>the promise.</em>',
      '<p class="lead">How a merge request can carry the intent behind a feature<br>and the decisions that shaped it.</p>'+note('A field guide for developers and reviewing agents'),True)
slide('The handoff','The conversation the reviewer missed',
      rows(('Planning','An agent asks whether a five-person minimum is enough. You agree that managers must never infer a score by comparing reports.'),
           ('Implementation','The dashboard hides small groups. Every individual report passes its tests.'),
           ('Review','A fresh agent sees the threshold check in the diff. Where would it find the promise about comparisons?'))+
      note('Carry the agreed outcome and the decisions that shaped it into review.'))
figures=Path('blog/what-the-diff-doesnt-tell-you/diagrams')
slide('Anonymous feedback','What did the remote employee say?',
      (figures/'sixth-response.svg').read_text()+
      note('All six answered. The manager knows the roster. Both reports clear the minimum of five.'))
slide('The model','What should reach the reviewer?',
      diagram('model','Three inputs to one review','Intent, decisions and the diff give the reviewer distinct evidence.',
      ''.join(node(4,5+i*110,306,a,b)+line(f'M310 {52+i*110}H{470+i*48}V162H788') for i,(a,b) in enumerate([('Intent','What must hold?'),('Decision log','Why this choice?'),('Code and diff','What actually happens?')]))+node(795,115,320,'Independent review','Compare and challenge'))+
      note('Carry the agreement and the reasons forward. Leave the full conversation behind.'))
slide('Intent • definition','What counts as intent?',
      '<p class="lead">The problem, observable outcome and boundaries that define a correct change.</p>'+
      rows(('Architecture test','Would this rule survive a complete rewrite? Two different solutions can satisfy the same intent.'),
           ('Binding constraint','The contract requires exact averages. The team can choose how to limit unsafe comparisons.'))+
      note('The planning spec can expire once its agreement is captured.'))
slide('Intent • contents','Seven questions for the author',
      rows(('Purpose','Which problem should disappear, and for whom?'),('Scope','Which actors, dependencies and part of the feature belong to this MR?'),
           ('Behavior','What should succeed, fail or change state?'),('Invariants','What must hold across every combination of reports?'),
           ('Acceptance','Which concrete examples demonstrate the rules?'),('Constraints','What existing behavior or binding limits must survive?'),('Non-goals','Which adjacent requests are deliberately excluded?')))
slide('Intent • boundaries','What can we safely infer?',
      rows(('Explicit · INV-02','The product owner requires anonymity across reports. The five-person rule alone cannot guarantee it.'),
           ('Derived · AC-02','Reversing the order of requests cannot justify disclosing both totals. The same subtraction works.'),
           ('Open · DEC-04','How should we explain a withheld report? The wording remains open. The privacy guarantee still applies.'))+
      note('A concrete example illustrates one combination. The invariant invites the reviewer to try others.'))
slide('Decisions • definition','Which choices deserve a record?',
      '<p class="lead">Keep a choice when knowing its rationale could change what a reviewer asks, challenges or recommends.</p>'+
      rows(('Keep','Scope clarifications, rejected alternatives, trade-offs, assumptions, limitations, deferred work and unresolved questions.'),
           ('Leave out','Routine renames, private reasoning, raw transcripts, secrets and abandoned debugging paths.'))+
      note('Capture the stated reason while the conversation is still available.'))
slide('Decisions • history','A change of mind leaves a trail',
      rows(('DEC-01 · scope','The product owner extends the agreement from isolated reports to everything a viewer can infer. Revision 2 adds INV-02.'),
           ('DEC-02 → DEC-03','The developer replaces custom filters with predefined groups. Managers lose flexibility. The catalog is easier to inspect.'),
           ('Still uncertain','Can someone combine the approved groups to reconstruct one response? A decision can rest on an untested assumption.'))+
      note('Record who decided, what changed, why, and which rules are affected.'))
slide('Workflow','One entry point for the engineer',
      flow('workflow',[('Extract','Spec, Jira, chat'),('Confirm','Intent revision'),('Implement','Log decisions'),('Review','Intent + diff first')],['AGENT','HUMAN','PAIR','REVIEWER'])+
      note('Proposed /mr-context modes · capture → update → publish. A skill needs host support to run automatically.'))
slide('Workflow • capture','Ask for judgment once',
      rows(('Before coding','Use the available plan, ticket and conversation. Show the outcome, exclusions and material conflicts. Ask the developer to confirm.'),
           ('During coding','Record only consequential changes. Reconfirm changed requirements and retain their authority. Avoid asking about unchanged text.'),
           ('Late capture','Disclose missing history. Label a reconstruction from code as draft until confirmed. It cannot reveal every omission.'))+
      note('Engineers review the summary. The agent writes the YAML.'))
slide('Workflow • storage','The records travel with the MR',
      rows(('Working session','Keep private drafts outside tracked files. Publish an authorized early draft for handoffs across machines.'),
           ('GitHub pilot','Put marked intent YAML in the PR body. Maintain one trusted-author decision comment. Preserve other edits.'),
           ('GitLab option','Link an uploaded intent snapshot and update one MR note. Check permissions. Links can be replaced.'),
           ('After merge','Retain history with the change. Retire local drafts. Promote lasting architecture policy separately.'))+
      note('An external store adds access and retention work. Start with the host the team already uses.'))
slide('Independent review','Read the rationale second',
      rows(('01   Check intent','Look for direct disclosures and combinations that reveal a score. Check that safe groups still receive useful results.'),
           ('02   Inspect code','Can one manager access the team report and both city reports? Try a roster split into groups of five, five and one.'),
           ('03   Challenge','DEC-03 limits the menu. It cannot prove every available combination is safe. Check its assumption against INV-02.'))+
      note('Bind findings to the head SHA and both record digests. Recheck after changes. A hash cannot prove approval.'))
slide('Independent review','What happens with three reports?',
      (figures/'three-reports.svg').read_text()+
      note('No city differs from the team by just one person. Combining three reports still reveals the remote score.'))
slide('Evidence','Will more context actually help?',
      rows(('Prior work','OpenSpec records design choices. Entire links sessions to commits. Sticky comments keep updates in one place.'),
           ('Reason for caution','The AGENTS.md study examined coding tasks. Whether targeted review context helps remains an open question.'),
           ('Pilot','Compare the same diffs with neither record, each alone and both. Measure omissions caught, false alarms, cost, author effort and bias.'))+
      note('Sources and study limits are in docs/research.md. A separate verification record is deferred.'))
slide('Pilot','What can a manager learn<br>by opening <em>both?</em>',
      '<p class="lead">Start with one skill, two records and a known omission.<br>Keep what measurably improves the review.</p>'+note('Appendix follows · Complete YAML examples for SURVEY-42'),True)
for name,cut in [('intent',20),('decisions',18)]:
    lines=Path(f'examples/{name}.yaml').read_text().splitlines()
    for part,block in enumerate([lines[:cut],lines[cut:]],1):
        slide('YAML appendix  /  SURVEY-42',f'{name}.yaml <em>· {part} of 2</em>',
              '<pre>'+escape(chr(10).join(block))+'</pre>')
css=Path('slides/theme.css').read_text()
out='''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MR Context — Intent and decisions</title>'''
out+='<!-- Reveal.js license\n'+(vendor/'LICENSE').read_text()+'-->\n<style>'+(vendor/'reveal.css').read_text()+'</style><style>'+css+'</style></head>'
out+='<body><main class="reveal"><div class="slides">'+'\n'.join(pages)+'</div></main>'
out+='<script>'+(vendor/'reveal.js').read_text()+'</script>'
out+='<script>Reveal.initialize({width:1280,height:760,margin:0.025,hash:false,transition:"none",center:false,controlsTutorial:false})</script></body></html>'
Path('slides/index.html').write_text(out)
