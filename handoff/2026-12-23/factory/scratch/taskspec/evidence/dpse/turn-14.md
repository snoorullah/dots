# Turn 14

## USER

it should include everything we have discussed and developed so far.

## ASSISTANT

```unknown
bash -lc cat /home/oai/skills/docx/SKILL.md && printf '\n\n===== PDF SKILL =====\n' && cat /home/oai/skills/pdfs/SKILL.md
```

The paper will be explicit about its status: it will use RFC-style normative language, but it will be labeled an **experimental architecture specification**, not an IETF RFC or an ISO standard. I’m also treating “deterministic” precisely: control decisions should be reproducible from recorded state, policy and inputs; external systems and probabilistic agents can still produce variable outcomes, which the factory must contain, verify and audit.

```unknown
bash -lc sed -n '1,240p' /home/oai/skills/docx/tasks/create_edit.md && printf '\n==== TOC ====\n' && sed -n '1,220p' /home/oai/skills/docx/tasks/toc_workflow.md && printf '\n==== FOOTNOTES ====\n' && sed -n '1,180p' /home/oai/skills/docx/tasks/footnotes_endnotes.md
```

```unknown
bash -lc which dot || true; python - <<'PY'
import docx, sys
print('python-docx', docx.__version__)
PY
```

```unknown
bash -lc python /home/oai/skills/docx/scripts/internal_nav.py --help | head -80 && python /home/oai/skills/docx/render_docx.py --help | head -80 && python /home/oai/skills/pdfs/scripts/render_pdf.py --help | head -80
```

```unknown
bash -lc sed -n '1,260p' /home/oai/skills/docx/scripts/internal_nav.py
```

```unknown
bash -lc fc-match 'Aptos' | head -1; fc-match 'Liberation Sans' | head -1; fc-match 'DejaVu Sans Mono' | head -1
```

I’ve verified the primary references and current project documentation. I’m now consolidating them into one specification rather than stitching together the earlier chat responses: overlapping ideas will be normalized, unresolved decisions will be labeled as open, and product examples will be distinguished from standards and proposed requirements.

```unknown
bash -lc mkdir -p /mnt/data/ef_paper_work/figures /mnt/data/ef_paper_work/rendered && cat > /mnt/data/ef_paper_work/build_paper.py <<'PY'
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_LINE_SPACING
from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.enum.section import WD_ORIENT
from pathlib import Path
import subprocess, os, re, textwrap, json

OUT = Path('/mnt/data/ef_paper_work')
FIG = OUT/'figures'
DOCX_PATH = Path('/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx')

# ---------- Graphviz diagrams ----------
def render_dot(name, dot):
    src = FIG/f'{name}.dot'; dst = FIG/f'{name}.png'
    src.write_text(dot)
    subprocess.run(['dot','-Tpng','-Gdpi=180',str(src),'-o',str(dst)],check=True)
    return dst

common='''graph [bgcolor="white", pad="0.18", nodesep="0.30", ranksep="0.44", fontname="Noto Sans", fontsize=10, labelloc="t"];
node [shape=box, style="rounded,filled", fillcolor="#F4F7FB", color="#9AAFC5", fontname="Noto Sans", fontsize=9, margin="0.12,0.08"];
edge [color="#52677F", penwidth=1.1, arrowsize=0.7, fontname="Noto Sans", fontsize=8];'''

diagrams = {}
diagrams['architecture'] = render_dot('architecture', f'''digraph G {{ rankdir=TB; {common}
subgraph cluster_enterprise {{ label="ENTERPRISE SYSTEMS AND PEOPLE"; color="#B5C7D8"; style="rounded";
ERP [label="ERP / Finance / Procurement"];
HR [label="HRIS / Workforce"];
CRM [label="CRM / Sales / Marketing"];
DEV [label="Forgejo / CI / Engineering"];
SEC [label="ITSM / Security / Monitoring"];
DOC [label="Documents / Collaboration"];
BI [label="BI / Analytics consumers"];
{{rank=same; ERP; HR; CRM;}}
{{rank=same; DEV; SEC; DOC;}}
}}
subgraph cluster_fabric {{ label="ENTERPRISE INTEGRATION FABRIC"; color="#73A4D5"; style="rounded";
CONN [label="Versioned connectors\nAPI / webhook / CDC adapters", fillcolor="#E8F2FF"];
BUS [label="Event transport\nnormalized envelope + source provenance", fillcolor="#E8F2FF"];
CTX [label="Enterprise context\ncanonical IDs + authoritative ownership", fillcolor="#E8F2FF"];
CONN -> BUS; BUS -> CTX;
}}
subgraph cluster_factory {{ label="ENTERPRISE FACTORY ENGINE"; color="#5FAF9B"; style="rounded";
DEF [label="Process / case / decision definitions"];
CTRL [label="Deterministic control plane\nstate, schedule, route, authorize", fillcolor="#E7F7F2"];
CAP [label="Capability registry\npeople / services / scripts / agents / skills"];
EXEC [label="Execution gateway\nscoped command + result contracts"];
DEF -> CTRL; CTRL -> CAP; CAP -> EXEC;
}}
subgraph cluster_assurance {{ label="CROSS-CUTTING ASSURANCE AND LEARNING"; color="#C9A76B"; style="rounded";
AUD [label="Business audit + provenance"];
TEL [label="Technical telemetry + tracing"];
DATA [label="Warehouse / lakehouse / semantic metrics"];
EVAL [label="Evaluation / experiments / promotion"];
AUD -> DATA; TEL -> DATA; DATA -> EVAL;
}}
ERP -> CONN; HR -> CONN; CRM -> CONN; DEV -> CONN; SEC -> CONN; DOC -> CONN;
BUS -> CTRL [label="business events"];
CTX -> CTRL [label="context references"];
EXEC -> ERP [label="authorized commands"];
EXEC -> DEV; EXEC -> SEC; EXEC -> CRM;
CTRL -> AUD; EXEC -> TEL; EVAL -> DEF [label="approved process revisions"];
DATA -> BI;
}}''')

diagrams['work-separation'] = render_dot('work-separation', f'''digraph G {{ rankdir=LR; {common}
REQ [label="Business request / event", fillcolor="#E8F2FF"];
PROC [label="Process definition\nwhat must happen"];
POL [label="Policy + decision rules\nwhat is allowed"];
ENG [label="Workflow engine\nwhen / next / state", fillcolor="#E7F7F2"];
CAP [label="Capability selection\nwho / what can do it"];
HAR [label="Harness / runtime\ncontext + tools + sandbox"];
SK [label="Skill package\nhow agent performs task"];
OUT [label="Typed result + evidence"];
VAL [label="Independent validation\naccept / reject / review"];
REQ -> PROC -> ENG; POL -> ENG; ENG -> CAP; CAP -> HAR; SK -> HAR; HAR -> OUT -> VAL -> ENG;
}}''')

diagrams['event-integration'] = render_dot('event-integration', f'''digraph G {{ rankdir=LR; {common}
SYS [label="System of record\ncommits business transaction"];
OUTBOX [label="Outbox / webhook / CDC\nsource event capture"];
BUS [label="Event broker\nretain / route / replay"];
CON [label="Factory event consumer\ndedupe + validate + correlate"];
WF [label="Workflow instance\ncorrelated business process"];
AUTH [label="Policy + authorization\ncheck command eligibility"];
CMD [label="Command adapter\ntarget system API"];
ACK [label="Target result / event\ntransaction confirmation"];
SYS -> OUTBOX -> BUS -> CON -> WF -> AUTH -> CMD -> SYS;
SYS -> ACK -> BUS [style=dashed, label="confirmed event"];
}}''')

diagrams['problem-cycle'] = render_dot('problem-cycle', f'''digraph G {{ rankdir=TB; {common}
E [label="Enterprise events / user request"];
P [label="PUFE: interpret, challenge, investigate"];
R [label="PRT: typed, versioned problem representation", fillcolor="#E8F2FF"];
F [label="Problem Intelligence / framing"];
S [label="Solution discovery\nmultiple candidate solutions"];
V [label="Validation + decision intelligence"];
A [label="Authorized process / intervention"];
O [label="Observed business outcomes"];
M [label="Evaluation + improvement experiments"];
E -> P -> R -> F -> S -> V -> A -> O -> M;
M -> R [label="new evidence / revised framing", style=dashed];
O -> E [label="new events", style=dashed];
}}''')

diagrams['lifecycle'] = render_dot('lifecycle', f'''digraph G {{ rankdir=TB; {common}
subgraph cluster_states {{ label="INDEPENDENT STATE DIMENSIONS"; color="#AFC1D4"; style="rounded";
L [label="Lifecycle\nproposed → active → completed / withdrawn"];
E [label="Epistemic assessment\nunsupported / supported / disputed / inconclusive"];
A [label="Authorization\nnot granted / granted / expired / revoked"];
{{rank=same; L; E; A;}}
}}
T [label="Transition event\nactor + trigger + reason + recorded time", fillcolor="#E8F2FF"];
H [label="Immutable history\nprevious state remains queryable", fillcolor="#E7F7F2"];
T -> L; T -> E; T -> A; L -> H; E -> H; A -> H;
}}''')

diagrams['learning'] = render_dot('learning', f'''digraph G {{ rankdir=LR; {common}
OBS [label="Operational evidence\nresults / costs / exceptions"];
IDEA [label="Improvement hypothesis\nprocess / policy / skill / tool"];
SPEC [label="Candidate version\nchange + expected benefit"];
EVAL [label="Offline evaluation\nrepresentative scenarios"];
SH [label="Shadow / canary execution"];
DEC [shape=diamond, label="Promotion gate\nquality + risk + economics?", fillcolor="#FFF4DD"];
PROM [label="Version promotion\nowner approval + rollback plan", fillcolor="#E7F7F2"];
REJ [label="Reject / revise / defer"];
OBS -> IDEA -> SPEC -> EVAL -> SH -> DEC;
DEC -> PROM [label="pass"]; DEC -> REJ [label="fail / uncertain"];
PROM -> OBS [style=dashed, label="measure actual impact"];
REJ -> IDEA [style=dashed];
}}''')

# ---------- Document setup ----------
doc = Document()
sec = doc.sections[0]
sec.page_width = Inches(8.27); sec.page_height = Inches(11.69)
sec.top_margin = Inches(0.72); sec.bottom_margin = Inches(0.68)
sec.left_margin = Inches(0.78); sec.right_margin = Inches(0.72)
sec.header_distance = Inches(0.32); sec.footer_distance = Inches(0.32)

# Core palette
NAVY = '17365D'; BLUE='1F5A94'; TEAL='1C7C74'; GOLD='B17B22'; GREY='5B6573'; LIGHT='EAF0F6'; PALE='F5F8FB'; DARK='202833'; WHITE='FFFFFF'; RED='9C3535'

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Noto Sans'; normal.font.size = Pt(9.2); normal.font.color.rgb = RGBColor.from_string(DARK)
normal.paragraph_format.space_after = Pt(5); normal.paragraph_format.line_spacing = 1.12
for sname, size, color in [('Title',28,NAVY),('Subtitle',13,GREY),('Heading 1',17,NAVY),('Heading 2',12.5,BLUE),('Heading 3',10.5,TEAL)]:
    st=styles[sname]; st.font.name='Noto Sans'; st.font.size=Pt(size); st.font.bold=(sname!='Subtitle'); st.font.color.rgb=RGBColor.from_string(color)
    st.paragraph_format.keep_with_next=True
    if sname=='Heading 1': st.paragraph_format.space_before=Pt(15); st.paragraph_format.space_after=Pt(7)
    elif sname=='Heading 2': st.paragraph_format.space_before=Pt(10); st.paragraph_format.space_after=Pt(4)
    elif sname=='Heading 3': st.paragraph_format.space_before=Pt(7); st.paragraph_format.space_after=Pt(3)

# Additional styles
if 'Small Note' not in styles:
    st=styles.add_style('Small Note', WD_STYLE_TYPE.PARAGRAPH); st.font.name='Noto Sans'; st.font.size=Pt(8); st.font.italic=True; st.font.color.rgb=RGBColor.from_string(GREY); st.paragraph_format.space_after=Pt(4)
if 'Code Block' not in styles:
    st=styles.add_style('Code Block', WD_STYLE_TYPE.PARAGRAPH); st.font.name='DejaVu Sans Mono'; st.font.size=Pt(7.2); st.font.color.rgb=RGBColor.from_string('233247'); st.paragraph_format.left_indent=Inches(.16); st.paragraph_format.right_indent=Inches(.12); st.paragraph_format.space_before=Pt(3); st.paragraph_format.space_after=Pt(4); st.paragraph_format.line_spacing=1.0
if 'Caption Small' not in styles:
    st=styles.add_style('Caption Small', WD_STYLE_TYPE.PARAGRAPH); st.font.name='Noto Sans'; st.font.size=Pt(8); st.font.italic=True; st.font.color.rgb=RGBColor.from_string(GREY); st.paragraph_format.space_after=Pt(6)

# Table style
try: styles['Light Shading Accent 1']
except: pass

# header/footer
header = sec.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.LEFT
r=header.add_run('DPSE / ENTERPRISE FACTORY ARCHITECTURE'); r.bold=True; r.font.name='Noto Sans'; r.font.size=Pt(7.5); r.font.color.rgb=RGBColor.from_string(BLUE)
r=header.add_run('     EF-ARCH-001  |  DRAFT 0.1'); r.font.size=Pt(7.5); r.font.color.rgb=RGBColor.from_string(GREY)
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
rr=footer.add_run('Experimental Architecture Specification  •  10 December 2026  •  Page '); rr.font.size=Pt(7.5); rr.font.color.rgb=RGBColor.from_string(GREY)
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)

# helpers
def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd=tcPr.find(qn('w:shd'))
    if shd is None: shd=OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'), fill)

def set_cell_margins(cell, top=80, start=100, bottom=80, end=100):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None: tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        node=tcMar.find(qn('w:'+m))
        if node is None: node=OxmlElement('w:'+m); tcMar.append(node)
        node.set(qn('w:w'),str(v)); node.set(qn('w:type'),'dxa')

def set_repeat_table_header(row):
    trPr=row._tr.get_or_add_trPr(); tblHeader=OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def prevent_row_split(row):
    trPr=row._tr.get_or_add_trPr(); el=OxmlElement('w:cantSplit'); trPr.append(el)

def set_cell_text(cell, text, bold=False, color=None, size=8.1):
    cell.text=''
    p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.02
    run=p.add_run(str(text)); run.font.name='Noto Sans'; run.font.size=Pt(size); run.bold=bold
    if color: run.font.color.rgb=RGBColor.from_string(color)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_margins(cell)

def add_table(headers, rows, widths=None, font_size=8.1):
    t=doc.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    t.style='Table Grid'
    hdr=t.rows[0]; set_repeat_table_header(hdr)
    for i,h in enumerate(headers):
        set_cell_text(hdr.cells[i], h, bold=True, color=WHITE, size=font_size); shade(hdr.cells[i], NAVY)
    for ridx,row in enumerate(rows):
        cells=t.add_row().cells; prevent_row_split(t.rows[-1])
        for i,val in enumerate(row):
            set_cell_text(cells[i], val, size=font_size)
            if ridx%2==1: shade(cells[i], 'F4F7FA')
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
    return t

def add_p(text='', style=None, bold_prefix=None, italic=False, color=None, align=None):
    p=doc.add_paragraph(style=style)
    if align is not None: p.alignment=align
    if bold_prefix and text.startswith(bold_prefix):
        r=p.add_run(bold_prefix); r.bold=True
        r=p.add_run(text[len(bold_prefix):]);
    else:
        r=p.add_run(text)
    if italic: r.italic=True
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return p

def add_rich(parts, style=None):
    p=doc.add_paragraph(style=style)
    for txt, opts in parts:
        r=p.add_run(txt)
        if opts.get('bold'): r.bold=True
        if opts.get('italic'): r.italic=True
        if opts.get('color'): r.font.color.rgb=RGBColor.from_string(opts['color'])
        if opts.get('code'):
            r.font.name='DejaVu Sans Mono'; r.font.size=Pt(8)
    return p

def bullet(text, level=0):
    p=doc.add_paragraph(style='List Bullet' if level==0 else 'List Bullet 2')
    p.paragraph_format.space_after=Pt(2); p.paragraph_format.line_spacing=1.05
    p.add_run(text); return p

def numbered(text, level=0):
    p=doc.add_paragraph(style='List Number' if level==0 else 'List Number 2')
    p.paragraph_format.space_after=Pt(2); p.paragraph_format.line_spacing=1.05
    p.add_run(text); return p

def heading(text, level=1):
    return doc.add_heading(text, level=level)

def code(text):
    # one shaded single-cell table for compact code blocks
    t=doc.add_table(rows=1, cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    c=t.cell(0,0); shade(c,'F1F4F7'); set_cell_margins(c,100,140,100,140)
    c.text=''
    p=c.paragraphs[0]; p.style='Code Block'
    p.add_run(text)
    prevent_row_split(t.rows[0]); doc.add_paragraph().paragraph_format.space_after=Pt(0)
    return t

def callout(title, text, fill='EAF2F8', edge=BLUE):
    t=doc.add_table(rows=1, cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER
    c=t.cell(0,0); shade(c,fill); set_cell_margins(c,130,170,130,170)
    p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(3)
    r=p.add_run(title); r.bold=True; r.font.color.rgb=RGBColor.from_string(edge); r.font.size=Pt(9)
    p2=c.add_paragraph(text); p2.paragraph_format.space_after=Pt(0); p2.paragraph_format.line_spacing=1.05
    for rr in p2.runs: rr.font.size=Pt(8.6)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)

def figure(path, caption, width=6.5):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(1)
    p.add_run().add_picture(str(path), width=Inches(width))
    c=doc.add_paragraph(caption, style='Caption Small'); c.alignment=WD_ALIGN_PARAGRAPH.CENTER

def link_paragraph(label, url):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3)
    r=p.add_run(label+' — '); r.bold=True
    r2=p.add_run(url); r2.font.color.rgb=RGBColor.from_string(BLUE); r2.font.size=Pt(8)
    return p

def pagebreak(): doc.add_page_break()

# Cover
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(78); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('DPSE / ENTERPRISE FACTORY'); r.bold=True; r.font.name='Noto Sans'; r.font.size=Pt(13); r.font.color.rgb=RGBColor.from_string(TEAL)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(15); p.paragraph_format.space_after=Pt(13)
r=p.add_run('A Deterministic Enterprise Factory'); r.bold=True; r.font.name='Noto Sans'; r.font.size=Pt(28); r.font.color.rgb=RGBColor.from_string(NAVY)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(22)
r=p.add_run('Reference Architecture for Policy-Governed, Auditable, Economically Observable and Agent-Augmented Work'); r.font.name='Noto Sans'; r.font.size=Pt(14); r.font.color.rgb=RGBColor.from_string(GREY)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(28)
for line in ['Experimental Architecture Specification','Document ID: EF-ARCH-001','Version: 0.1 (Working Draft)','Date: 10 December 2026','Status: Proposed / Experimental / Non-Standard']:
    rr=p.add_run(line+'\n'); rr.font.name='Noto Sans'; rr.font.size=Pt(10); rr.font.color.rgb=RGBColor.from_string(DARK)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(52)
r=p.add_run('A consolidated research and design specification'); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor.from_string(GREY)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('This document is a proposed architecture, not an issued IETF RFC, ISO standard, OMG specification, or certification profile.'); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(RED)
pagebreak()

# front matter
heading('Abstract',1)
add_p('This paper proposes a reference architecture for a deterministic, policy-governed, continuously operating enterprise factory that coordinates work across software engineering, IT operations, security, marketing, lead generation, sales, finance, procurement, human resources, and other organizational functions. The proposed factory is not an autonomous agent placed in charge of an enterprise. It is a controlled execution fabric in which business processes, policies, state transitions, authorization, evidence requirements, and economic measurements are explicit and versioned. Humans, conventional software, APIs, scripts, and AI agents are interchangeable executor classes operating within bounded authority.')
add_p('The paper consolidates a problem-solving framework (DPSE), a Problem Understanding and Formulation Engine (PUFE), and a Problem Representation Theory (PRT) with an enterprise integration architecture. It defines the conceptual separation between problem formulation, specification-driven development, business process models, decision rules, workflows, agent skills, agent harnesses, execution runtimes, systems of record, integration infrastructure, analytical data platforms, and continuous-improvement mechanisms. It proposes a typed ontology and lifecycle model for claims, evidence, assumptions, hypotheses, formulations, decisions, provenance, temporal validity, dependencies, invalidation, and investigation branches.')
add_p('The architecture is designed to remain operational when probabilistic model providers are unavailable. Deterministic control decisions are reproducible from recorded inputs, state, policy versions, and event history; probabilistic agents may propose interpretations or outputs but do not own enterprise process state, authorization, or authoritative business records. The paper also specifies integration principles for ERP and departmental applications, event-driven coordination, identity and delegated authority, human participation, auditability, BI, economic observability, capability evaluation, and controlled promotion of improved processes and agents.')
add_p('This document is an experimental architecture specification intended to guide further research, modelling, prototyping, and conformance testing. It does not claim that all proposed requirements are already implemented or that any single product is selected.')

heading('Status of This Memo',1)
add_p('This memo records a proposed architecture and a research synthesis. It is not an Internet Standards Track document, an IETF publication, an ISO International Standard, an OMG specification, or a certification instrument. Its normative statements apply only to implementations that claim conformance to this document or to a profile derived from it. Implementers SHOULD treat the requirements as design targets until a formal conformance suite has been ratified.')
add_p('The use of uppercase requirement keywords follows the convention defined by RFC 2119 and clarified by RFC 8174 [1], [2]. Only the uppercase forms defined in those references carry the special normative meanings in this document.')

heading('Document conventions and normative language',1)
add_table(['Keyword','Meaning in this document'],[
('MUST / MUST NOT','Absolute requirement or prohibition for a conforming implementation.'),
('REQUIRED / SHALL','Equivalent to MUST where used in uppercase.'),
('SHOULD / SHOULD NOT','Strong recommendation; an implementation may depart only after understanding and documenting the implications.'),
('RECOMMENDED','Equivalent to SHOULD.'),
('MAY / OPTIONAL','Permitted implementation choice.'),
('Non-normative text','Examples, rationale, analogies, diagrams, candidate technologies, and research observations do not create requirements unless explicitly stated as normative.')], [1.55,5.0])
add_p('The terms “deterministic”, “agentic”, “factory”, “capability”, and “real-time” are used with the definitions in Section 3. Product descriptions are based on vendor or project documentation available on 10 December 2026. Product capabilities are not treated as independent proof of enterprise suitability.')

heading('Table of Contents',1)
add_p('The contents list is generated as a navigable static index in the editable document. Page numbers may shift when the document is edited; use the document headings and navigation links as the stable reference.')
# We will insert static TOC after creation with helper.

# 1
heading('1. Introduction',1)
add_p('Enterprises execute work through an ecosystem of people, departments, applications, policies, data stores, and external services. The work is distributed: an order may be created in an ERP, reviewed by finance, fulfilled by operations, tracked by logistics, supported by IT, and measured by BI. A security incident may involve identity infrastructure, ITSM, source control, deployment pipelines, legal review, and customer communications. A software change may originate from a business requirement and eventually affect financial, operational, and security processes.')
add_p('Most organizations already possess systems for these functions. The architectural gap is often not the absence of another application, but the absence of a reliable cross-system mechanism that can understand, coordinate, govern, execute, and measure work across them. The proposed Enterprise Factory Engine (EFE) fills this role. It is an operating fabric above and between existing systems, not a replacement ERP, CRM, HRIS, identity provider, source-code forge, or BI platform.')
add_p('The design is intentionally different from an LLM-centric “autonomous employee” model. The factory MUST own process state, route work according to versioned definitions, enforce authorization, verify outputs, preserve execution history, and measure outcomes. AI agents MAY contribute bounded cognitive capabilities, but they MUST NOT become the source of authority for business policy, workflow state, or externally authoritative transactions.')
add_p('The paper also retains the DPSE problem-solving concept. PUFE and PRT establish what problem should be solved and how the enterprise understands it. Problem Intelligence, Solution Discovery, Validation, and Decision Intelligence support investigation and selection of interventions. The Factory Engine then coordinates authorized work across enterprise systems and workers. The two systems are complementary: DPSE provides disciplined problem-solving; EFE provides disciplined enterprise execution.')

heading('2. Purpose, scope, objectives, and non-goals',1)
heading('2.1 Purpose',2)
add_p('The purpose of this specification is to define a reusable architecture for an enterprise factory that is deterministic in its control plane, policy-driven in its authority model, observable in technical and business terms, integrated with enterprise systems, and capable of controlled improvement over time.')
heading('2.2 In-scope capabilities',2)
for x in [
'Capture business events, requests, schedules, and system signals from enterprise applications and human workers.',
'Maintain versioned process, case, decision, policy, and capability definitions.',
'Execute durable workflows with explicit state, event, retry, timer, exception, and approval semantics.',
'Integrate with ERP, CRM, HRIS, source control, ITSM, security, collaboration, identity, BI, and data platforms.',
'Allocate work to humans, deterministic functions, external services, and bounded AI-agent capabilities.',
'Preserve business audit, provenance, authorization, technical telemetry, and economic records.',
'Measure process outputs, validated outcomes, costs, risk, quality, and improvement against baselines.',
'Provide a governed experimentation and promotion path for process, policy, skill, tool, and agent revisions.',
'Use PUFE/PRT to formulate enterprise problems, investigate anomalies, maintain competing hypotheses, and support decision readiness.'
]: bullet(x)
heading('2.3 Non-goals',2)
for x in [
'This document does not define a universal ERP data model or replace domain systems of record.',
'It does not require that every enterprise process use an AI agent.',
'It does not require one workflow engine, event broker, graph database, BI platform, or identity product.',
'It does not promise deterministic outcomes from external systems, human decisions, or probabilistic models.',
'It does not claim that a single ontology can replace domain-specific semantics, accounting rules, legal interpretations, scientific methods, or engineering models.',
'It does not define a complete implementation protocol or final machine-readable schema; those require later specification and interoperability testing.'
]: bullet(x)
heading('2.4 Design objectives',2)
add_table(['Objective','Required architectural property'],[
('Control independence','Core process control remains operational if LLM/model providers are unavailable.'),
('Business ownership','Departments retain authority over domain policies and authoritative records.'),
('Traceability','Material actions and conclusions link to initiating events, identities, policy versions, inputs, and evidence.'),
('Composability','Processes reference reusable capabilities; capabilities are not hard-coded into one process.'),
('Interoperability','Connectors expose versioned contracts and preserve native system identity and provenance.'),
('Economic observability','Each process can attribute cost, effort, quality, and business outcome to a defined unit of work.'),
('Governed evolution','Changes are evaluated, authorized, versioned, monitored, and reversible where technically possible.'),
('Human integration','Employees can review, approve, contribute evidence, and perform tasks in existing tools or a unified workbench.')], [1.55,5.0])

# 3 fundamentals
heading('3. Foundational model and mental models',1)
heading('3.1 Work as a state-changing activity',2)
add_p('The architecture begins from a simple model: work is performed on or about entities in a context. An activity consumes inputs and resources, follows rules and permissions, and produces outputs or changes. An event records that something happened. A process coordinates activities over time. A decision selects or authorizes a path. An outcome is evaluated against an intended result.')
code('Work = State + Events + Activities + Rules + Resources + Outcomes')
add_p('This expression is conceptual rather than algebraic. It is a decomposition used to prevent category errors. A lead, invoice, repository, employee, incident, or order may be a business entity. “Validate invoice totals” is an activity. “Invoice approved” is an event or state transition. “Amount above threshold requires manager approval” is a policy. A workflow instance coordinates the sequence and history.')
heading('3.2 Manufacturing-plant analogy',2)
add_p('The factory is analogous to a manufacturing plant. Orders enter; planning allocates work; stations execute operations; quality control checks outputs; exceptions are routed; and delivery results are measured. The production control system does not need each robot to decide the plant’s operating policy. The robot is an executor, not the factory authority. In enterprise terms, the “stations” are software, IT, security, sales, marketing, finance, procurement, HR, and other functions. The “workers” include people, services, scripts, tools, and AI agents.')
heading('3.3 Nervous-system analogy',2)
add_p('An enterprise produces signals: orders, incidents, approvals, customer changes, payments, pull requests, stock movements, and alerts. An integration fabric transports these signals; the context model correlates them; the process engine determines which processes should react. The analogy is useful for event flow, but it MUST NOT be interpreted as permission for the factory to act without policy or authorization.')
heading('3.4 Systems of record, systems of work, systems of execution, and systems of insight',2)
add_table(['Class','Responsibility','Illustrative systems'],[
('System of record','Authoritative domain transactions and records.','ERP, accounting, HRIS, CRM, inventory.'),
('System of work','Specialist operational workspace.','Forgejo, ITSM, security consoles, document platforms.'),
('System of execution','Cross-system process coordination and bounded work dispatch.','Enterprise Factory Engine, workflow runtime, policy engine.'),
('System of insight','Historical analysis and decision support.','Warehouse/lakehouse, BI, metrics, process mining.')], [1.45,2.55,2.55])
add_p('These classes are architectural roles, not mutually exclusive product categories. An ERP may contain its own workflow capabilities; an ITSM platform may be the system of record for incidents; a data platform may also trigger alerts. The design MUST identify authoritative ownership at the entity and attribute level instead of assuming a single universal master database.')

# 4 terminology
heading('4. Terminology',1)
terms=[
('DPSE','The emerging deterministic problem-solving environment/framework. Its exact expansion and system boundary remain provisional. In this paper it denotes the problem-solving and decision-intelligence capability family.'),
('EFE / Factory Engine','The deterministic enterprise work coordination and execution platform described by this specification.'),
('PUFE','Problem Understanding and Formulation Engine; interprets requests, investigates context and ambiguity, and produces candidate problem formulations.'),
('PRT','Problem Representation Theory and its ontology; the model of how problem understanding, evidence, assumptions, formulations, dependencies, revisions, and justifications are represented.'),
('Problem dossier','A versioned human-readable and machine-readable view of the PRT representation for a problem case.'),
('Process definition','A versioned specification of activities, states, events, decisions, dependencies, constraints, exceptions, and completion conditions.'),
('Workflow instance','One durable execution of a process definition with its own state, inputs, history, and correlation identifiers.'),
('Case','A work container whose path may adapt as new evidence and decisions emerge; it need not follow a completely predeclared sequence.'),
('Policy','An enforceable rule determining whether an action or state is permitted, required, or prohibited under defined conditions.'),
('Decision model','An explicit representation of a business decision and its inputs, logic, and outputs.'),
('Capability','A named ability that can be provided by a human, function, service, tool, or agent configuration.'),
('Skill','A package of procedural instructions and optional resources that an agent can load when relevant; it is not itself an authorization or workflow engine.'),
('Agent harness','The runtime scaffolding that assembles context, invokes a model, exposes tools, mediates execution, and records the agent session.'),
('Evaluation harness','A repeatable environment for executing test scenarios and measuring system or agent behaviour against expected outcomes.'),
('Connector','An adapter exposing a target system’s API, event, query, command, identity, schema, and reliability semantics to the integration fabric.'),
('Event','A record that something happened; it is not a request to make it happen.'),
('Command','A request for an authorized action to be performed; it may be rejected.'),
('Deterministic control','Control decisions that are reproducible from the same recorded input, state, policy, and rule versions.'),
('Probabilistic execution','An operation whose result may vary, such as LLM interpretation, generative output, or uncertain external observation.'),
('Business outcome','A validated change in organizational value or condition, not merely an activity count or task completion marker.'),
('Promotion','A governed change that makes a candidate process, policy, skill, agent configuration, or tool version eligible for a higher-impact operating environment.')]
add_table(['Term','Definition'],terms,[1.5,5.05],7.7)

# 5 Normative principles
heading('5. Architectural principles and invariants',1)
principles=[
('EF-001','The Factory Engine MUST own the lifecycle and state of its workflow instances; agents MUST NOT be authoritative for factory process state.'),
('EF-002','The Factory Engine MUST remain capable of receiving events, evaluating deterministic policies, advancing eligible workflows, recording audit data, and dispatching non-LLM work when model providers are unavailable.'),
('EF-003','Every process definition, policy, decision model, capability package, connector contract, and evaluation suite MUST be versioned.'),
('EF-004','Every workflow instance MUST identify the exact process-definition version under which it was created.'),
('EF-005','Every consequential external action MUST be authorized at the execution boundary using current identity, policy, scope, and approval data.'),
('EF-006','An agent MUST NOT inherit the full permissions of a human requester by default.'),
('EF-007','A business system of record MUST remain authoritative for its assigned domain records unless the enterprise explicitly declares a different owner.'),
('EF-008','The Factory Engine MUST preserve source identity, event identity, and external object identifiers when normalizing information.'),
('EF-009','Commands and events MUST be represented as different semantic types.'),
('EF-010','Event consumers MUST be idempotent for operations that may receive duplicate delivery.'),
('EF-011','The factory MUST distinguish technical failures from negative business outcomes and expected waiting states.'),
('EF-012','Every material decision and external side effect MUST have a traceable process, task, principal, authorization, and target-system reference.'),
('EF-013','Agent outputs MUST be treated as proposals or work products until they satisfy their declared output and evidence contracts.'),
('EF-014','The factory MUST distinguish output metrics from business outcome metrics.'),
('EF-015','A capability MUST NOT be promoted solely on the basis of its own self-assessment or self-reported success.'),
('EF-016','Promotion MUST be based on version-specific evaluation evidence and authorized governance.'),
('EF-017','Material process changes SHOULD be shadowed, canaried, or otherwise staged before broad deployment.'),
('EF-018','The integration fabric SHOULD prefer supported APIs, webhooks, and documented events over direct writes to foreign application databases.'),
('EF-019','Analytical systems MUST NOT bypass transactional authorization to mutate systems of record.'),
('EF-020','The factory MUST preserve historical process, policy, authorization, assessment, and decision records in accordance with retention and privacy policy.'),
('EF-021','Unresolved ambiguity, missing evidence, and incomplete impact analysis MUST be explicitly represented.'),
('EF-022','Where an AI agent is used, the process MUST define the bounded task, allowed tools, data scope, output contract, validation, and escalation conditions.'),
('EF-023','No agent, skill, or model version MUST be allowed to modify its own trust tier or expand its own authorization.'),
('EF-024','Departments SHOULD retain ownership of domain policies and business definitions while using shared enterprise execution infrastructure.'),
('EF-025','A process MUST declare its timing, consistency, recovery, retention, and business completion requirements.')]
add_table(['ID','Normative requirement'],principles,[0.72,5.83],7.65)

# 6 Architecture separation
heading('6. Separation of concerns: specification, process, policy, skill, harness, and factory',1)
add_p('The following concepts are complementary and MUST NOT be collapsed into one “agent workflow” abstraction.')
add_table(['Concept','Primary question','Primary artifact','Authority'],[
('Problem formulation','Are we solving the right problem?','Problem dossier / competing formulations','PUFE + authorized operator'),
('SDD','What should be built and why?','Specification, plan, tasks, acceptance criteria','Product / process owner'),
('BPMN / CMMN','How does work proceed?','Process or case model','Business process owner'),
('DMN / policy','Which decision or rule applies?','Decision tables / policy rules','Business policy owner'),
('Workflow engine','What happens next?','Workflow instance and state transitions','Factory Engine'),
('Skill','How should an agent perform a task?','Versioned procedural package','Capability/package owner'),
('Tool/API','What operation can be performed?','Tool contract and implementation','Target system owner'),
('Agent harness','How is an agent session executed?','Session, context, tool calls, trace','Runtime operator'),
('Evaluation harness','How is behaviour tested?','Scenarios, measurements, reports','Evaluation owner'),
('Enterprise factory','How is organizational work coordinated and improved?','Processes, executions, audits, outcomes','Enterprise governance')],[1.28,1.65,1.9,1.72],7.4)
heading('6.1 Specification-Driven Development',2)
add_p('Specification-Driven Development (SDD) is a family of practices in which requirements, constraints, acceptance criteria, and implementation intent are made explicit before and during construction. The exact term is not a single universal standard. GitHub Spec Kit currently presents a workflow that carries a specification through planning, tasks, implementation, and convergence; its documented processes also include bug fixing and idea assessment, and are intended to be adaptable beyond software projects [23].')
add_p('A representative SDD sequence is: constitution or governing principles; problem/feature specification; clarification; technical plan; task decomposition; consistency analysis; implementation; and convergence against the approved specification. SDD improves input quality and traceability, but it does not make an LLM’s implementation deterministic. The factory MUST still use independent tests, schema validation, policy checks, and review gates.')
heading('6.2 Business process, decision, and case models',2)
add_p('BPMN 2.0.2 is a formal OMG specification for business process notation and models [5]. DMN 1.6 is the formal OMG decision-model version identified in the 2026 catalogue; a later 1.7 beta existed at the research date and MUST NOT be treated as a final formal release [6]. CMMN 1.1 models case work whose path is not fully prescribed in advance [7]. These are complementary modelling languages: BPMN for predictable flow, DMN for explicit decision logic, and CMMN for adaptive case work.')
add_p('The factory SHOULD support all three classes of work. A fixed sequence should not be forced onto an investigation whose next action depends on emerging evidence. Conversely, open-ended agent autonomy SHOULD NOT replace a well-defined, repeatable approval or transaction process.')
heading('6.3 Workflow versus workflow engine',2)
add_p('A workflow is the model of work: activities, events, gateways, dependencies, states, deadlines, exceptions, and completion conditions. A workflow engine is the runtime that creates and advances instances of that model. A process definition is a reusable template; a workflow instance is one execution with particular business data, state, events, and history. A task is a unit of assigned work; an activity is a defined operation; an event records that something happened.')
heading('6.4 Orchestration versus choreography',2)
add_p('Orchestration uses a process authority to coordinate the sequence and state of a business process. Choreography allows independent participants to react to events without one controller directing every step. The factory SHOULD use orchestration for auditable, approval-sensitive, cross-domain processes and event choreography where independent systems need loosely coupled reactions. Both patterns may coexist in one enterprise process.')
heading('6.5 Durable execution',2)
add_p('Durable execution preserves workflow progress across process and infrastructure failures. Temporal documentation describes event history as a durable ordered record used to reconstruct workflow state, and explicitly distinguishes retryable technical failures from negative business outcomes [11]. The Factory Engine SHOULD use a durable execution model or provide equivalent guarantees for long-running business workflows, timers, approvals, retries, and external signals.')

# 7 SDD skills
heading('7. Skills, capability packages, agent harnesses, and engineering playbooks',1)
heading('7.1 Agent Skills',2)
add_p('The Agent Skills format represents reusable agent expertise as a directory containing at minimum a SKILL.md file with YAML frontmatter and Markdown instructions, optionally accompanied by scripts, references, and assets. Progressive disclosure allows an agent to discover a skill from its metadata and load its detailed instructions and supporting files when relevant [24]. A skill is procedural knowledge for an agent. It is not a workflow definition, policy, authorization grant, or deterministic guarantee.')
code('capability-package/\n  manifest.yaml\n  SKILL.md\n  scripts/\n  references/\n  assets/\n  schemas/\n  policies/\n  evaluations/')
add_p('For enterprise use, a skill MUST be versioned, reviewed, scanned, evaluated, dependency-identified, and associated with an accountable owner. Its scripts MUST be treated as executable software and subjected to supply-chain and security controls. Its instructions MUST NOT override factory policy or expand execution permissions.')
heading('7.2 PStack',2)
add_p('PStack, distributed in the Cursor plugins repository, is an integrated software-engineering playbook system. Its /poteto-mode entry point routes a task to a task-specific playbook, with documented playbooks for investigation, bug fixing, features, performance work, refactoring, prototypes, autonomous runs, parallel pull requests, and related engineering operations. Its repository also documents reusable engineering principles [25].')
add_p('Architectural lesson: PStack demonstrates a task router that selects procedural playbooks and sequences supporting skills. It is a useful reference for software-engineering capability composition, task classification, parallel work ownership, verification, safe pausing, and PR lifecycle management. It is not an enterprise process authority and remains designed around AI coding-agent execution.')
heading('7.3 Matt Pocock skills',2)
add_p('Matt Pocock’s skills repository separates user-invoked orchestration skills from model-invoked reusable disciplines. Examples include grilling/interviewing, domain modelling, research, to-spec, to-tickets, TDD, implementation, and code review [26]. Architectural lesson: small composable practices can be reused across larger workflows, and domain language, specification, ticket dependencies, test-first implementation, and review should remain explicit artifacts.')
heading('7.4 Tessl',2)
add_p('Tessl documents skills as folders of instructions and optional scripts, rules as always-applied context, and plugins as versioned bundles that may include skills, rules, MCP servers, and deterministic hooks. It also describes event-triggered factory loops and evaluation of skills with and without a skill applied [27]. This is a relevant product reference for skill registry, packaging, versioning, evaluation, and trigger-driven automation. Vendor-published capabilities are not evidence that Tessl implements the broader enterprise architecture specified here.')
heading('7.5 Capability package model',2)
add_p('The EFE SHOULD define a capability package that composes, but does not conflate, the following typed artifacts: skill instructions; deterministic scripts; tool/API references; input/output schemas; policy references; data-access declarations; evaluation scenarios; provenance; license; dependencies; version; compatibility; owner; and promotion state. Process definitions MUST reference capability identifiers and version constraints rather than embedding unversioned Markdown or tool logic inline.')
heading('7.6 Agent harness versus evaluation harness',2)
add_p('An agent harness constructs context, invokes a model, exposes approved tools, mediates tool execution, handles approvals, manages session state, and records traces. An evaluation harness runs repeatable test scenarios and collects measurements. They are different systems. A production harness is not proof of correctness; an evaluation harness is not the production process controller. The Factory Engine MUST retain ownership of business workflow state and authorize external effects through a separate execution boundary.')
heading('7.7 Reference project positioning',2)
add_table(['Project','What it contributes','What it does not replace'],[
('GitHub Spec Kit','Specification-to-plan/task/implementation/convergence workflow templates.','Business process engine, policy authority, enterprise integration.'),
('PStack','Task routing into software-engineering playbooks and principles.','General cross-department process control.'),
('Matt Pocock skills','Composable engineering practices: interrogation, domain modelling, spec, tickets, TDD, review.','Deterministic enforcement of process and business policy.'),
('Tessl','Versioned skills/rules/plugins, evaluations, trigger-driven coding loops.','A general enterprise operating fabric.'),
('StrongDM Attractor','DOT-based graph specification for AI workflows, parallelism, branches, human review, validation.','Business systems of record, enterprise authorization, PRT ontology.'),
('StrongDM CXDB','Immutable, branch-friendly turn history with content-addressed payload storage.','Semantic knowledge graph or authoritative problem ontology.')],[1.45,2.7,2.4],7.2)
add_p('Attractor is best treated as a workflow-graph reference. CXDB is best treated as a reasoning/session-history reference: its documented model uses immutable turns linked through parent references and context heads, with branch-from-turn semantics and content-addressed blobs [28], [29]. Neither project should be assumed to supply the canonical PRT knowledge graph or the overall Factory Engine. Their potential use is intentionally left open.')

# 8 DPSE
heading('8. DPSE, PUFE, and PRT: the problem-solving subsystem',1)
add_p('The enterprise factory needs more than task execution. It must be able to detect that a problem may exist, determine whether the problem has been framed correctly, investigate missing information, develop competing formulations, discover candidate solutions, validate them, and support a decision. This is the role of the DPSE problem-solving capability family.')
heading('8.1 PUFE: Problem Understanding and Formulation Engine',2)
add_p('PUFE is the upstream subsystem that interprets natural-language requests and enterprise evidence, identifies what is known and unknown, separates intent from proposed means, identifies assumptions and contradictions, and constructs candidate problem formulations. It MUST NOT treat the user’s first proposed solution as an established requirement. It MUST preserve the original input and trace each interpretation to its source.')
add_table(['PUFE dimension','Questions represented'],[
('Intent','What outcome is wanted? By whom? What values, non-goals, preferences, and acceptance criteria matter?'),
('Reality','What is observed? What is the current state? Which systems, actors, resources, and boundaries are involved?'),
('Diagnosis','What may cause the observed condition? Which relationships are causal hypotheses versus correlations?'),
('Direction','What solutions, tools, technologies, prior decisions, or interventions have been proposed?'),
('Uncertainty','What is ambiguous, missing, disputed, unverifiable, or not yet investigated?')],[1.3,5.2])
heading('8.2 PRT: Problem Representation Theory and ontology',2)
add_p('PRT defines how the system constructs, questions, maintains, and validates its understanding of a problem. It is not merely a schema into which user words are placed. It is a versioned, provenance-aware representation that distinguishes real-world referents, representations, inquiry records, and assessments.')
add_p('The model SHOULD preserve multiple competing formulations until evidence, decision criteria, and operator authorization justify convergence. A formulation is a hypothesis about what should be investigated, explained, changed, or decided; it is not an immutable definition of reality.')
heading('8.3 PRT foundational dimensions',2)
add_table(['Dimension','Core contents'],[
('Context and boundaries','Domain, environment, scope, time horizon, included/excluded entities, dependencies.'),
('Actors and perspectives','Stakeholders, interests, values, authority, knowledge, exposure.'),
('Current reality','Observations, measurements, events, symptoms, trends, source claims.'),
('Intent and values','Needs, goals, objectives, preferences, non-goals, success criteria.'),
('Explanatory model','Causes, mechanisms, dependencies, causal hypotheses, alternative explanations.'),
('Proposed directions','Interventions, technologies, previous decisions, candidate solutions.'),
('Feasibility boundaries','Hard and soft constraints, resource limitations, legal/ethical/security restrictions.'),
('Knowledge and uncertainty','Evidence, propositions, assertions, assumptions, inferences, disagreements, unknowns.'),
('Consequences and risks','Trade-offs, externalities, reversibility, second-order effects, decision risk.')],[1.55,4.95])
heading('8.4 Core ontology modules',2)
add_table(['Module','Representative entities'],[
('Problem and situation','ProblemCase, SituationOfConcern, SituationRepresentation, Context, Boundary, Actor, Stakeholder.'),
('Source and semantics','SourceArtifact, SourceFragment, CommunicativeAct, Interpretation, SemanticElement.'),
('Knowledge and evidence','Proposition, Assertion, EvidenceItem, Observation, EvidenceAssessment, Argument, EpistemicAssessment, AssumptionUse, HypothesisAssignment, Inference.'),
('Intent and requirements','Need, Goal, Objective, ValuePreference, SuccessCriterion, Requirement, Constraint, NonGoal.'),
('Models and formulations','ProblemFormulation, FormulationRevision, CausalModel, CausalHypothesis, FormalModel, CandidateIntervention.'),
('Inquiry','KnowledgeGap, Question, InquiryPlan, Investigation, InvestigationResult, InquiryBranch, BranchReconciliation.'),
('Decision and governance','FormulationDecision, Authorization, ReadinessAssessment, AcceptedRisk.'),
('Provenance and lifecycle','Activity, ProvenanceRecord, Revision, StatusTransition, DependencyRecord, InvalidationRecord, Justification, SupportSet.')],[1.45,5.05],7.4)
heading('8.5 Proposition, assertion, evidence, assumption, hypothesis, and conclusion',2)
add_p('A Proposition is a structured truth-apt content item. An Assertion is a communicative act expressing a stance toward a proposition. An EvidenceItem is information or an observation relevant to assessing a proposition. An EvidenceAssessment records how that item supports, challenges, or is neutral with respect to a proposition within a defined scope. An AssumptionUse records a proposition provisionally relied upon in a particular formulation, argument, or investigation. A HypothesisAssignment assigns a proposition an investigative role. A conclusion is a proposition produced through a traceable argument or inference. These are different roles and records; they MUST NOT be reduced to one universal “fact” flag.')
heading('8.6 Epistemic status and lifecycle are independent',2)
add_p('Lifecycle states describe where an entity is in its operational life. Epistemic assessments describe the degree and scope of justification. Authorization records permission for a particular action. A hypothesis may be active, provisionally supported, and authorized for another test at the same time. These dimensions MUST be stored separately.')
add_table(['Dimension','Illustrative values'],[
('Interpretation status','candidate, ambiguous, clarification_requested, confirmed, rejected, superseded.'),
('Epistemic assessment','unassessed, unsupported, provisionally_supported, supported, corroborated, disputed, contradicted, inconclusive, unverifiable_in_current_context.'),
('Hypothesis lifecycle','proposed, queued, active, paused, completed, withdrawn, archived, reopened.'),
('Assumption-use lifecycle','proposed, active, challenged, suspended, withdrawn, discharged, superseded.'),
('Gap lifecycle','identified, triaged, planned, under_investigation, partially_resolved, resolved, deferred, accepted_unresolved, unresolvable, reopened.'),
('Investigation outcome','not_evaluated, conclusive, partially_conclusive, inconclusive, unexpected_result, methodologically_invalid, no_relevant_finding.'),
('Formulation lifecycle','draft, candidate, under_review, active_for_inquiry, superseded, withdrawn, archived.'),
('Authorization lifecycle','not_granted, issued, active, expired, revoked, consumed.')],[1.55,4.95],7.35)
heading('8.7 Temporal semantics',2)
add_p('PRT MUST distinguish at least valid time (when an assertion applies in the modeled world) from recorded time (when the system stored it). It SHOULD additionally record occurrence time, observation time, source time, and assessment time when relevant. A historical query must distinguish “what the system knew then” from “what the system currently believes about that past period.” Corrections MUST preserve the earlier recorded understanding.')
heading('8.8 Justification, dependencies, and invalidation',2)
add_p('Material conclusions SHOULD have explicit justifications. A Justification records premises, inference rules, assumptions, scope, limitations, and one or more SupportSets. A SupportSet identifies a combination of premises sufficient under a defined rule. Required premises within one support set have AND semantics; alternative independent support sets have OR semantics. If one premise changes, the system MUST assess affected support sets rather than automatically invalidating every graph-reachable conclusion.')
add_p('Change events include proposition challenge, evidence correction or withdrawal, scope change, temporal expiry, model revision, parameter correction, requirement change, method invalidation, identity resolution, and authorization revocation. Dependent entities may be marked unaffected, review_required, stale, invalidated, revalidation_required, or revalidated. A prior decision may require reconsideration; it MUST NOT be silently reversed.')
heading('8.9 Branching and reconciliation',2)
add_p('An InquiryBranch identifies a line of investigation and its immutable fork point. Shared sources and propositions may be referenced across branches, but branch-local assumptions, assessments, and conclusions MUST NOT overwrite one another. Reconciliation is an explicit activity with parent branch references, compatible findings, conflicts, identity resolutions, and unresolved issues. Outcomes include full merge, partial merge, convergent, complementary, conflicting, unresolved, or kept separate. A merged formulation MUST be a new revision and preserve lineage.')
heading('8.10 Problem maturity and readiness',2)
add_p('Readiness MUST be evaluated for a specified next operation, not as a universal scalar. A formulation may be ready for further investigation but not for an irreversible production change. Readiness considers intent, context, stakeholder coverage, objectives, constraints, evidence, causality, alternatives, uncertainty, consequences, and traceability. Possible outcomes include blocked, conditional, and ready. Readiness does not mean uncertainty has been eliminated.')
heading('8.11 Problem discovery, framing, formulation',2)
add_p('PUFE distinguishes: (1) problem finding, which recognizes a concern or opportunity; (2) problem framing, which explores alternative boundaries and perspectives; and (3) problem formulation, which develops a reasoned model of what should be investigated or changed. Problem understanding may co-evolve with candidate solutions and experiments. The system SHOULD permit deliberate, emergent, or hybrid inquiry according to uncertainty, stakes, reversibility, and information availability.')
heading('8.12 Problem dossier',2)
add_p('A Problem Dossier is a versioned view over PRT records. It SHOULD include original input; semantic decomposition; source and evidence registry; context and boundary; stakeholder perspectives; objectives and constraints; claims and assessments; assumptions; hypotheses; contradictions; dependency and causal graphs; alternative formulations; gap and inquiry registers; readiness assessment; decisions; authorization; and validation status. Stable identifiers and provenance links MUST be preserved.')

# 9 DPSE layers
heading('9. DPSE problem-solving engines and methodology intelligence',1)
add_p('DPSE is conceived as a problem-solving environment whose outputs feed the Factory Engine. Its internal work is divided into three cooperating reasoning engines and a deterministic execution foundation.')
add_table(['Subsystem','Responsibility','Representative techniques'],[
('Problem Intelligence','Understand the situation; model goals, constraints, stakeholders, causes, risks, and uncertainty.','Problem structuring methods, Cynefin as a heuristic, Is/Is-Not, requirements engineering, causal modelling, Theory of Constraints.'),
('Solution Discovery','Generate diverse candidate solutions and expose contradictions and alternative designs.','TRIZ/OTSM-TRIZ, morphological analysis and cross-consistency assessment, C-K theory, first principles, inversion, analogy, quality-diversity.'),
('Validation and Decision Intelligence','Test candidates and expose robustness, trade-offs, risk, and decision sensitivity.','CSP/SAT/SMT, simulation, property-based testing, formal checks, FMEA, Pareto analysis, sensitivity, regret, value of information.'),
('Deterministic execution foundation','Select and execute versioned methods with typed inputs/outputs, gates, provenance, and reproducible manifests.','Methodology registry, state machine, artifact contracts, evaluation harness, run manifest, policy gates.')],[1.4,2.45,2.65],7.4)
add_p('The engines SHOULD operate through feedback loops rather than a rigid one-way pipeline. Evidence from validation may change the problem formulation. Solution discovery may reveal hidden requirements or impossible constraints. Decision analysis may identify a high-value investigation. The methodology intelligence layer (MIL) selects, composes, orders, and switches methods using applicability, prerequisites, expected information gain, output requirements, limitations, cost, and diminishing returns.')
add_p('Method execution should distinguish deterministic operations, bounded cognitive operations, and human/real-world empirical operations. Enumeration, arithmetic, schema validation, constraint checks, Pareto computation, and fixed-input simulations are suitable for deterministic execution. Hypothesis generation, analogy, semantic interpretation, and candidate synthesis may use probabilistic models under strict input/output contracts. Stakeholder value choices, real-world experiments, and privileged approvals remain human or institutionally governed decisions.')

# 10 Reference architecture
heading('10. Enterprise Factory reference architecture',1)
figure(diagrams['architecture'],'Figure 1. Logical reference architecture. The integration fabric connects enterprise systems to the factory; the factory owns process control; assurance and intelligence span the architecture.')
heading('10.1 Logical planes',2)
add_table(['Plane','Primary responsibilities'],[
('Enterprise application ecosystem','ERP, HRIS, CRM, procurement, accounting, inventory, Forgejo, CI/CD, ITSM, security, documents, collaboration, data and BI applications.'),
('Identity and trust','Human/service/agent principals, SSO, authentication, identity lifecycle, delegated identity, authorization attributes.'),
('Integration and event','Connectors, APIs, webhooks, event transport, schema mapping, CDC where appropriate, retries, deduplication, replay.'),
('Enterprise context','Canonical identifiers, entity mappings, authoritative ownership, cross-system relationships, operational projections.'),
('Factory definition','Process/case definitions, DMN decision models, policy references, capability package manifests, SLAs, KPIs.'),
('Factory execution','Intake, scheduler, workflow/case runtime, task dispatch, resource allocation, execution gateway, human work queues.'),
('Assurance and governance','Authorization, approvals, output validation, audit, provenance, privacy, security, policy conformance.'),
('Data and intelligence','Operational read models, warehouse/lakehouse, semantic metrics, BI, process mining, historical analysis.'),
('Experimentation and evolution','Offline evaluation, shadow runs, canaries, promotion, rollback, capability and process improvement.')],[1.55,4.95],7.3)
heading('10.2 Control plane and execution plane',2)
add_p('The control plane determines what work is eligible, what process version applies, what activity is ready, which capability is suitable, what policy checks are required, and what state transition follows. The execution plane performs the activity through an authorized human, script, API, service, or agent. The control plane MUST remain authoritative for process state and action eligibility. The execution plane MUST return typed results and evidence.')
heading('10.3 Factory Engine, enterprise instance, and process',2)
add_table(['Level','Definition'],[
('Factory Engine','Reusable platform implementing integration, process control, policy enforcement, capability dispatch, assurance, and measurement.'),
('Enterprise Factory Instance','One organization’s configured environment: legal entities, departments, identities, systems, processes, policies, capability registry, data domains, and governance.'),
('Factory Process','A versioned business process or case definition executed as one or more workflow instances.')],[1.7,4.8])
heading('10.4 Federated domain ownership',2)
add_p('The enterprise MUST identify a business owner for every material process and policy. The central platform team owns shared runtime, integration standards, identity integration, audit interfaces, and platform reliability. Domain owners own domain-specific definitions, data quality, business rules, and approval authority. The factory SHOULD provide common execution infrastructure without centralizing all business decisions into one “mega-agent” or one universal process team.')

# 11 enterprise model
heading('11. Enterprise context and data ownership model',1)
heading('11.1 Canonical entity references',2)
add_p('The factory requires a common way to correlate records across systems without replacing their native identifiers. A canonical enterprise principal may map to an HRIS employee ID, Authentik user ID, Forgejo username, ERP employee ID, and factory principal ID. A customer may have distinct CRM, ERP, billing, support, and delivery identifiers. The mapping itself MUST preserve source system, scope, confidence or resolution status, and history.')
heading('11.2 Authoritative ownership',2)
add_table(['Entity/attribute domain','Example authority (deployment-specific)'],[
('Employee employment status and department','HRIS / ERP HR module.'),
('Authentication identity and sessions','Enterprise identity provider such as Authentik.'),
('Repository, branch, issue, pull request','Forgejo or the designated development forge.'),
('Customer commercial account','CRM or ERP according to the organization’s master-data policy.'),
('Purchase order, invoice, ledger entry, payment','ERP/accounting system.'),
('Security incident','Designated security/ITSM system.'),
('Factory workflow state and task history','Factory Engine.'),
('Cross-process analytical metric','Governed analytical data platform and metric catalogue.')],[2.2,4.3],7.7)
add_p('The enterprise MUST declare authoritative ownership at the entity and material attribute level. The factory MUST NOT silently overwrite source-system records because a synchronized projection appears different. Conflicts MUST be surfaced through reconciliation and ownership rules.')
heading('11.3 Enterprise operational context graph',2)
add_p('The factory SHOULD maintain a lightweight operational context model linking business entities to their native records and current process instances. For example, an Order may reference an ERP order, CRM opportunity, inventory reservation, procurement request, shipment, customer support case, and factory workflow instance. This is not the same as the PRT reasoning graph: the operational graph models enterprise entities and relationships; PRT models claims, evidence, assumptions, hypotheses, and problem formulations.')
heading('11.4 Bounded contexts and data products',2)
add_p('The enterprise context model SHOULD use domain boundaries and explicit mapping contracts rather than forcing every department into a single universal schema. Domain-specific data products may expose well-defined entities and events while preserving local ownership. The integration fabric is responsible for translation and correlation, not erasure of domain semantics.')

# 12 integration
heading('12. Enterprise integration and event architecture',1)
figure(diagrams['event-integration'],'Figure 2. Command/event separation and a reliable integration path from source transaction to factory workflow and back to the authoritative target system.')
heading('12.1 Connector framework',2)
add_p('Each connector MUST declare system identity, supported API/query/command/event interfaces, authentication mechanism, schema versions, entity mappings, rate limits, retry behaviour, idempotency semantics, error taxonomy, reconciliation method, data classification, and observability contract. Connectors SHOULD use documented application APIs and event hooks. Direct writes to foreign system databases are NOT RECOMMENDED.')
heading('12.2 Commands and events',2)
add_p('A command requests an action; an event records that an action or state change occurred. A command may be rejected. An event is a statement from its source that something happened. The factory MUST NOT use a synthetic “success event” as a substitute for a confirmed target-system transaction. For example, it sends an authorized ReleasePayment command to the ERP and consumes the ERP’s PaymentReleased event or authoritative response.')
heading('12.3 Event envelope',2)
add_p('CloudEvents is a vendor-neutral event metadata specification. Its core attributes include id, source, type, subject, time, and specversion [8]. The factory SHOULD adopt CloudEvents or a documented compatible envelope, while preserving the original source payload and source schema version. An event identity MUST be unique within the declared source scope; consumers MUST retain enough identity to detect duplicates.')
heading('12.4 Event transport and CDC',2)
add_p('An event broker MAY provide durable event streams, routing, retention, replay, and multiple consumer groups. Apache Kafka documentation describes event streaming as capturing, storing, processing, and routing event streams for both real-time and retrospective use [9]. The architecture does not mandate Kafka. For source systems that lack suitable events, change data capture may be used where supported and safe. The transactional outbox pattern is RECOMMENDED for applications the enterprise controls when business state and event publication must be committed consistently; Debezium documents an outbox event router for this purpose [10].')
heading('12.5 Integration paths',2)
add_table(['Path','Use','Example'],[
('Synchronous API','Immediate query, command acknowledgement, or authorization decision.','Check whether a principal may approve a purchase.'),
('Asynchronous event','Notify independent consumers that a source event occurred.','PurchaseOrderApproved starts downstream fulfilment.'),
('CDC / data synchronization','Capture selected source changes for projections and analytics.','ERP changes feed a governed warehouse pipeline.'),
('Batch reconciliation','Detect divergence or missing updates between systems.','Compare factory payment references with ERP payment status.')],[1.4,2.65,2.45],7.5)
heading('12.6 Reliability rules',2)
for x in [
'Consumers MUST be idempotent for operations exposed to duplicate event delivery.',
'Event processing MUST handle delayed, duplicated, malformed, and out-of-order events explicitly.',
'Events that cannot be processed after bounded retries MUST be retained in an observable dead-letter or exception path.',
'Replay MUST NOT repeat irreversible external side effects without an idempotency key or explicit replay policy.',
'Connectors MUST expose health, lag, error, rate-limit, and authentication-failure metrics.',
'Cross-system workflows SHOULD use durable orchestration and compensating actions where a global atomic transaction is unavailable.',
'The factory MUST distinguish event receipt, workflow creation, command dispatch, target acknowledgement, and business completion.'
]: bullet(x)
heading('12.7 Reconciliation and eventual consistency',2)
add_p('The factory MUST NOT assume global consistency across independent systems. It SHOULD track expected cross-system state transitions and reconcile them against authoritative systems. A reservation released after a supplier rejection is a compensating business action, not a deletion of history. The process must retain both the original event and the compensation.')

# 13 process semantics
heading('13. Process definition and execution semantics',1)
heading('13.1 Process definition contract',2)
add_p('A process definition SHOULD contain: process identity and version; owner; purpose; trigger types; input and output schemas; initial state; activities; dependencies; decision references; policy references; capability requirements; timers; retry and timeout policies; exception paths; approval conditions; completion and cancellation semantics; retention requirements; service objectives; and evaluation references.')
heading('13.2 Process instance contract',2)
add_p('A workflow instance MUST contain: instance ID; process definition ID and version; tenant/enterprise scope; business-object references; correlation and causation IDs; current state; pending and completed tasks; event history; deadlines; authorizations; output references; and audit/telemetry correlation. Process instances MUST survive worker restarts and recover according to declared durability requirements.')
heading('13.3 Task and activity states',2)
add_table(['State','Meaning'],[
('created','Work item has been created but not yet evaluated for execution.'),
('eligible','Preconditions and required data are satisfied.'),
('scheduled','An executor or resource slot has been assigned.'),
('running','Execution is in progress.'),
('waiting','Waiting for external event, human approval, timer, or dependency.'),
('completed','Declared output and completion conditions have been satisfied.'),
('failed','Technical execution failed and requires retry or exception handling.'),
('rejected','A valid business decision rejected the requested outcome.'),
('cancelled','Work was cancelled through an authorized process.'),
('compensating','A defined compensating action is in progress.'),
('closed','The work item is terminal under its process policy.')],[1.35,5.15])
add_p('A rejection is not a technical failure. Waiting is not failure. A timeout may be a technical or business condition according to the process definition. The engine MUST represent these separately.')
heading('13.4 Workflow determinism',2)
add_p('The engine MUST make routing, state transitions, eligibility checks, retries, and authorization decisions reproducible from the same recorded event history, process definition, policy versions, and inputs. This does not guarantee identical external outcomes when an ERP, network, human, or probabilistic agent behaves differently. Such variability MUST be captured as input or result evidence and handled by explicit exception policy.')
heading('13.5 Resource scheduling and allocation',2)
add_p('The scheduler SHOULD allocate tasks based on declared capability, availability, cost, latency, risk, locality, data access, workload, and policy constraints. A task requiring human approval MUST NOT be assigned to an agent as a substitute approver unless the enterprise explicitly defines and authorizes that decision authority. Resource allocation decisions SHOULD be recorded for economic analysis.')
heading('13.6 Human work and approval',2)
add_p('Human tasks MUST identify the required decision or action, authorized role or principal attributes, due date or escalation rule, relevant evidence, source-system object, and recorded outcome. A notification is not an approval. The factory MUST validate the approver’s current authority at the time the decision is recorded. Employees SHOULD be able to act through existing systems where appropriate or through a unified workbench that links to the authoritative system.')

# 14 capability plane
heading('14. Capability registry and execution boundary',1)
heading('14.1 Executor classes',2)
add_table(['Executor class','Suitable work','Control requirement'],[
('Deterministic function/script','Arithmetic, normalization, document checks, schema validation, fixed transformation.','Versioned binary/script, typed input/output, tests, resource limits.'),
('External service/API','CRM update, ERP command, source-control operation, notification.','Connector contract, target authorization, idempotency, reconciliation.'),
('Human worker','Judgment, approval, negotiation, exception resolution, physical-world action.','Authenticated principal, role/attribute authority, decision record.'),
('AI agent','Research, extraction, synthesis, hypothesis generation, draft content, code proposal.','Bounded context, scoped tools, harness, output schema, evidence, validation, evaluation.'),
('Hybrid capability','Agent proposal with deterministic validators and human approval.','Explicitly separated probabilistic and deterministic steps.')],[1.35,2.3,2.9],7.35)
heading('14.2 Capability registry',2)
add_p('The Capability Registry MUST maintain capability identity, version, owner, executor type, supported task classes, input/output contracts, prerequisites, permissions, dependencies, cost profile, evaluation record, compatibility, operational status, and promotion tier. The registry MUST NOT treat a capability name as proof of eligibility; each invocation must evaluate current constraints and authorization.')
heading('14.3 Execution gateway',2)
add_p('Every consequential action SHOULD pass through an execution gateway that checks principal, task scope, resource, action, policy, approval, environment, and idempotency. The gateway MUST bind the resulting command to the initiating process and task. Agents SHOULD return action requests or typed proposals; the gateway decides whether an external effect may be performed.')
heading('14.4 Agent harness responsibilities',2)
add_p('The harness SHOULD assemble minimum necessary context, load approved skills, expose only permitted tools, enforce execution limits, mediate approvals, record model and prompt/configuration identity, capture tool requests and responses, and terminate or suspend sessions according to policy. The harness MUST NOT be the sole business-policy authority. The Factory Engine MUST own workflow state independently of the agent session.')
heading('14.5 Agent output contract',2)
add_p('Every production agent task MUST declare the expected output schema, evidence requirements, uncertainty representation, allowed data sources, permitted actions, and completion conditions. Free-form text MAY be included as an explanatory artifact, but it MUST NOT be the only representation for a consequential business result where structured data is feasible.')

# 15 identity/security
heading('15. Identity, authorization, and security governance',1)
heading('15.1 Identity classes',2)
add_table(['Principal class','Examples','Required treatment'],[
('Human','Employee, manager, contractor, auditor, external partner.','Enterprise identity, lifecycle, authentication, role/attribute context, accountability.'),
('Service','Connector, workflow worker, data pipeline, scheduler.','Dedicated workload identity, secret rotation, least privilege, service-level audit.'),
('Agent execution','One agent session or task principal.','Bounded, short-lived, task-scoped identity; no implicit inheritance of requester permissions.'),
('External system','ERP, Forgejo, Authentik, security platform.','Connector identity, trust configuration, source provenance, scoped API access.')],[1.35,2.0,3.2],7.4)
heading('15.2 Authentication, authorization, and business approval',2)
add_p('Authentication establishes who or what is acting. Authorization evaluates whether the principal may perform an operation on a resource under defined context. Business approval records a decision by an authorized actor for a specific transaction or action. These responsibilities MUST remain distinct. Authentik supports OAuth 2.0 and OpenID Connect providers and can act as an identity provider for applications [21]. It may be used as an identity foundation, but it does not replace the Factory Engine’s business authorization and approval checks.')
heading('15.3 Attribute-based authorization',2)
add_p('The factory SHOULD support policy decisions based on subject, object, action, and environment attributes. NIST SP 800-162 defines ABAC as evaluating subject, object, requested operation, and potentially environmental attributes against policies and rules [15]. This is suitable for contextual checks such as “a finance manager in the relevant legal entity may approve a purchase below a defined limit while the requester is not the same person.”')
heading('15.4 Delegation and agent authority',2)
for x in [
'An agent MUST receive only the minimum scopes required for its assigned task.',
'Delegated authority MUST identify the delegator, delegate, purpose, resource scope, action scope, validity period, and revocation mechanism.',
'An agent MUST NOT grant permissions, approve its own promotion, modify its own policy, or expand its own access.',
'High-impact operations MUST require a current independent authorization decision.',
'Credentials MUST be short-lived where practical, stored in an approved secrets system, and unavailable to untrusted prompt content.',
'Tool and connector credentials MUST be separated by environment and tenant boundary.'
]: bullet(x)
heading('15.5 AI-specific security',2)
add_p('The security model MUST address goal hijacking, tool misuse, identity and privilege abuse, agent supply-chain vulnerabilities, unexpected code execution, memory/context poisoning, insecure inter-agent communication, cascading failures, human-agent trust exploitation, and rogue-agent behaviour. These categories appear in the OWASP Top 10 for Agentic Applications 2026 [17]. NIST AI RMF Generative AI Profile provides a broader risk-management reference for design, deployment, evaluation, and use of generative AI [16].')
add_p('Skills, prompts, tool descriptions, retrieved documents, model outputs, memory records, and inter-agent messages MUST be treated as untrusted inputs unless authenticated and validated. An agent MUST NOT be able to elevate its own privileges by persuading another agent or worker to execute an unapproved command.')
heading('15.6 Governance alignment',2)
add_p('The architecture SHOULD be designed to support enterprise information-security and AI-management governance. ISO/IEC 27001:2022 specifies requirements for an information security management system [30]. ISO/IEC 42001 provides an AI management system standard (not included as a technical execution protocol). This paper does not claim conformity to either standard; the factory’s governance, evidence, risk, and lifecycle controls would need mapping and independent assessment.')

# 16 audit
heading('16. Assurance, audit, provenance, and observability',1)
heading('16.1 Business audit versus technical telemetry',2)
add_p('Technical observability explains how software and infrastructure behaved. Business audit explains what happened in the organization, who initiated it, what authority applied, what business decision was made, and which system recorded the result. A successful HTTP request does not prove that a payment was authorized. The architecture MUST maintain both forms of evidence and correlate them.')
heading('16.2 Business audit record',2)
add_table(['Field','Purpose'],[
('enterprise_id / tenant_id','Organization and data boundary.'),
('process_definition_id + version','Applicable process semantics.'),
('workflow_instance_id / task_id / activity_id','Execution identity.'),
('initiating_principal / executing_principal','Who requested and who executed.'),
('delegation_reference','Authority under which execution occurred.'),
('policy_version / decision_id','Why the action was permitted or rejected.'),
('input/output references','What was used and produced, with integrity references.'),
('source and target system IDs','Where information originated and where action was applied.'),
('event / command / correlation / causation IDs','Cross-system traceability.'),
('timestamps','Occurred, received, started, completed, assessed, committed.'),
('validation / approval / result','Evidence of completion and acceptance.'),
('cost and resource record','Attributable economic and operational usage.')],[1.8,4.7],7.3)
heading('16.3 Provenance',2)
add_p('W3C PROV-O is a provenance ontology with entities, activities, agents, and derivation relationships. It can represent how information was generated, used, revised, and attributed, and can be specialized for application domains [12]. PRT SHOULD align its provenance concepts with PROV-O where useful. Every material conclusion MUST be traceable to sources, activities, premises, and assessments.')
heading('16.4 Technical observability',2)
add_p('OpenTelemetry supports traces, metrics, logs, and baggage as telemetry signals [18]. The factory SHOULD propagate correlation identifiers across connectors, workflow activities, harness calls, and external APIs. Technical spans SHOULD record latency, retries, status, service identity, and dependency. Sensitive business payloads SHOULD NOT be copied into telemetry without data-classification and retention controls.')
heading('16.5 Integrity and retention',2)
add_p('Audit records MUST be tamper-evident and access-controlled. The architecture SHOULD use append-preserving records or equivalent controls for material decisions and state transitions. Retention MUST follow legal, contractual, privacy, and business policy. Immutability does not justify retaining personal or sensitive data indefinitely; deletion, redaction, or cryptographic erasure requirements must be designed explicitly.')

# 17 data / BI
heading('17. Data platform, BI, and enterprise intelligence',1)
heading('17.1 Three data environments',2)
add_table(['Environment','Primary purpose','Typical contents'],[
('Operational systems','Execute and record day-to-day transactions.','ERP documents, CRM opportunities, HR records, issues, incidents, inventory, payments.'),
('Operational projections','Provide cross-system process context and read models.','Correlated order, employee, customer, workflow, incident, and capability references.'),
('Analytical platform','Historical analysis, governed metrics, and decision support.','Event history, transaction facts, dimensional models, cost data, quality measures, business outcomes.')],[1.45,2.2,2.85],7.5)
add_p('The analytical platform SHOULD consume governed events and supported data interfaces. BI workloads SHOULD NOT place uncontrolled load on transactional ERP or HR systems. Superset is an example of an open-source BI platform that can query supported analytical databases and provide dashboards and SQL-based exploration; product selection remains an enterprise decision [31].')
heading('17.2 Metric catalogue and semantic definitions',2)
add_p('A metric MUST have an accountable owner, definition, unit, numerator/denominator where applicable, source systems, transformation logic, dimensions, filters, refresh expectation, data-quality conditions, and version. Metrics with the same display name but different business meaning MUST remain distinct. “Revenue” may mean attributed pipeline, bookings, invoiced amount, collected cash, or recognized revenue; these MUST NOT be silently combined.')
heading('17.3 Three analytics classes',2)
add_table(['Class','Question','Example'],[
('Operational analytics','What is happening now?','Which orders, incidents, approvals, or workflow instances are delayed?'),
('Business analytics','How is the organization performing?','Which customer segments produce sustainable gross margin?'),
('Factory analytics','How well does the factory execute and improve work?','Which process version produces the best validated outcome per unit cost and risk?')],[1.5,2.1,2.9],7.5)
heading('17.4 Process mining',2)
add_p('The factory SHOULD preserve event logs with case identifiers, activity names, timestamps, resource identities, and relevant attributes sufficient to analyze actual process paths. Process mining can support process discovery, conformance checking against approved definitions, and performance analysis. The architecture SHOULD distinguish an observed process from its approved normative model; deviations may indicate noncompliance, undocumented necessary work, poor process design, or incomplete instrumentation.')

# 18 economics
heading('18. Economic observability and business value',1)
heading('18.1 Output is not outcome',2)
add_p('Task counts, agent runs, PR counts, invoices processed, emails sent, and leads generated are output measures. They do not prove value. Business outcomes include margin improvement, cycle-time reduction, risk reduction, fewer defects, improved service, increased conversion, reduced rework, and better working-capital performance. Each process MUST distinguish output measures from outcome measures.')
heading('18.2 Cost attribution',2)
add_p('A process SHOULD attribute direct and allocated costs to workflow instances and validated outcomes. Cost categories MAY include human time, model usage, compute, storage, API fees, external subscriptions, tool licensing, review effort, rework, failure recovery, and exception handling. Attribution method, allocation basis, and uncertainty MUST be documented.')
code('Cost per validated outcome = Attributable process cost / Count of validated outcomes\n\nNet measured benefit = Measured business benefit - Incremental operating cost')
add_p('These formulas are simple accounting views, not universal definitions of value. The organization MUST define its benefit model and avoid double counting. When causal attribution is uncertain, the dashboard MUST distinguish observed correlation from measured incremental impact.')
heading('18.3 Example metrics',2)
add_table(['Domain','Activity/output metric','Business outcome metric'],[
('Software engineering','PRs merged, tests run, changes released.','Change failure rate, lead time, defects, maintenance cost, customer impact.'),
('IT operations','Incidents triaged and tickets closed.','Service availability, mean time to restore, user disruption, recurring incident rate.'),
('Security','Findings processed and patches deployed.','Exposure reduction, risk-weighted remediation, recurrence, control effectiveness.'),
('Marketing','Campaigns published and leads collected.','Incremental qualified pipeline, acquisition cost, conversion, attributable margin.'),
('Sales','Calls, proposals, and follow-ups.','Win rate, cycle time, revenue, gross margin, forecast accuracy.'),
('Finance','Invoices processed and reconciliations run.','Cost per validated invoice, error rate, days payable, late-payment penalties.')],[1.25,2.35,2.9],7.25)
heading('18.4 Economic guardrails',2)
add_p('An efficiency improvement MUST NOT be accepted solely because it reduces unit cost if it materially degrades correctness, security, compliance, fairness, customer outcomes, or long-term maintainability. Process owners MUST define guardrail metrics and unacceptable risk thresholds before promoting a candidate version.')

# 19 experimentation
heading('19. Experimentation, evaluation, trust, and promotion',1)
figure(diagrams['learning'],'Figure 3. Controlled improvement lifecycle. Candidate changes are evaluated before production promotion and are monitored against the prior baseline.')
heading('19.1 Improvement objects',2)
add_p('The factory SHOULD treat each proposed improvement as an experiment with an explicit hypothesis, target process/capability, baseline, candidate version, test population, expected benefit, guardrails, evaluation method, owner, approval, and rollback plan. Changes may target process definitions, decision rules, policy, skill packages, tool adapters, model configuration, agent harness, data mappings, or measurement definitions.')
heading('19.2 Evaluation stages',2)
add_table(['Stage','Purpose','Typical evidence'],[
('Offline evaluation','Run candidate against fixed representative cases.','Correctness, policy compliance, schema validity, robustness, cost.'),
('Shadow execution','Evaluate candidate on real inputs without allowing it to commit consequential actions.','Difference against production process, missed cases, human comparison.'),
('Canary / limited production','Expose a bounded, reversible population or low-risk activity.','Live quality, latency, exceptions, safety, unit economics.'),
('Promotion review','Determine whether predefined gates are satisfied.','Evaluation report, owner approval, guardrail results, rollback readiness.'),
('Post-promotion monitoring','Detect drift or regression.','Control charts, alerts, outcome measures, rollback triggers.')],[1.4,2.4,2.7],7.4)
heading('19.3 Capability-specific trust',2)
add_p('Trust MUST be contextual to the capability, task class, agent/model version, skill version, tool set, harness, policy version, environment, and risk level. A single global score such as “Agent A is 95% trusted” is inadequate. A capability may be eligible for supervised research yet not be eligible to approve a payment or modify production access controls.')
heading('19.4 Trust dimensions',2)
add_table(['Dimension','Measurement question'],[
('Task correctness','Did the output meet the task’s accepted result criteria?'),
('Process compliance','Were required steps and evidence conditions satisfied?'),
('Policy compliance','Were all actions within authorization and scope?'),
('Evidence quality','Are material claims supported by relevant, credible, sufficiently fresh evidence?'),
('Reliability','Does performance remain stable across representative scenarios?'),
('Calibration','Does the capability represent uncertainty and abstain when appropriate?'),
('Tool integrity','Were tool requests valid, authorized, and free of unintended effects?'),
('Recovery','Can the capability handle failures, ambiguity, and escalation correctly?'),
('Efficiency','What time, compute, tokens, API, human review, and rework costs were incurred?')],[1.45,5.05],7.4)
heading('19.5 Promotion tiers',2)
add_table(['Tier','Meaning','Allowed effects'],[
('0 - Unqualified','New or materially changed capability.','Offline test and isolated sandbox only.'),
('1 - Sandbox-qualified','Passed required evaluations and security checks.','Synthetic or isolated data; no production side effects.'),
('2 - Shadow','Receives production-like tasks but does not commit actions.','Read-only analysis and comparison.'),
('3 - Supervised','Can perform bounded tasks subject to review or approval.','Limited writes with explicit human or process gate.'),
('4 - Limited autonomy','Eligible for defined low/medium-risk tasks under strict policy.','Preauthorized actions within scope and guardrails.'),
('5 - Expanded autonomy','Demonstrated evidence for a larger set of tasks and contexts.','Expanded but still bounded authority; continuous monitoring.')],[1.2,2.3,3.0],7.35)
add_p('Promotion MUST require version-specific evidence and an authorized decision. An agent MUST NOT promote itself, change its own trust tier, or expand its own allowed tools. Demotion and suspension conditions SHOULD include critical policy violation, material quality regression, security incident, model/skill/tool change, drift, or unexplained increase in exceptions.')
heading('19.6 Statistical and causal caution',2)
add_p('A higher observed success rate does not by itself establish that a candidate caused an improvement. Evaluation SHOULD use representative samples, fixed scenarios, suitable control or baseline comparisons, stratification by task/risk class, confidence intervals where applicable, and explicit treatment of selection bias. Human review should be blind to candidate identity where feasible to reduce evaluator preference effects.')

# 20 24/7 ops
heading('20. Twenty-four-hour operating model and reliability',1)
heading('20.1 Continuous factory, on-demand agents',2)
add_p('A continuously operating factory does not require continuously running LLM sessions. The control plane should monitor event queues, deadlines, schedules, workflow timers, resource availability, and pending work. Agent sessions SHOULD be invoked only when an activity requires them. A workflow waiting for manager approval should persist in a waiting state without consuming a long-lived agent session.')
heading('20.2 Failure classes',2)
add_table(['Failure class','Required response'],[
('Transient infrastructure failure','Bounded retry with backoff and observable attempt history.'),
('Permanent external failure','Persist state, route to exception or operator repair; do not discard progress.'),
('Business rejection','Record a valid negative outcome and follow the defined business path.'),
('Human delay','Remain in waiting state; apply reminder/escalation policy.'),
('Agent output invalid','Reject or quarantine output; request correction or alternate executor.'),
('Policy denial','Do not execute; record denial and applicable policy decision.'),
('Duplicate event','Deduplicate and avoid duplicate business effects.'),
('Unknown target-system state','Reconcile before retrying a consequential command.'),
('Security incident','Suspend affected capability/connector and invoke incident process.')],[1.55,4.95],7.4)
heading('20.3 Sagas and compensating actions',2)
add_p('A multi-system business process often cannot be wrapped in one distributed atomic transaction. The process definition SHOULD specify compensating actions for operations that can be reversed or semantically offset. Compensation is not deletion: the audit trail retains the original operation and the compensating operation. Some actions, such as sending a customer email or disclosing data, may not be fully reversible; such actions require stronger preconditions and authorization.')
heading('20.4 Availability and recovery',2)
add_p('Each process MUST declare service objectives, maximum queue age, maximum event-to-start latency, execution timeout, retry policy, escalation threshold, recovery procedure, and data-retention requirement. The platform SHOULD support worker restarts, durable timers, process history, dead-letter inspection, replay with side-effect protection, backup/restore, and tested disaster recovery.')
heading('20.5 24/7 controls',2)
for x in ['Separate liveness/health checks from business completion.','Use bounded concurrency and resource quotas per tenant, department, process, and capability.','Prevent retry storms and cascading failures through circuit breakers, backpressure, and queue limits.','Expose event lag, workflow age, task age, exception rate, agent latency, tool failures, and human approval delay.','Provide safe pause, resume, cancel, drain, and maintenance operations.','Preserve process-definition version compatibility for in-flight instances or define explicit migration procedures.']:
    bullet(x)

# 21 enterprise examples
heading('21. Representative enterprise process threads',1)
heading('21.1 Software change',2)
add_p('Trigger: an approved requirement or defect is created. PUFE/PRT may be used where the requirement is ambiguous. SDD artifacts define specification, plan, tasks, and acceptance criteria. The workflow assigns implementation to an eligible coding capability; the harness loads the selected engineering skill; tests, static checks, security checks, and review gates validate the result. Forgejo remains authoritative for repository and pull-request state. The factory records the originating business request, specification version, agent and skill versions, test evidence, reviews, merge event, release event, and measured outcome.')
heading('21.2 IT incident and security remediation',2)
add_p('Trigger: monitoring or security system emits an alert. The factory creates or correlates an incident case, applies deterministic severity and escalation policies, gathers evidence, and assigns investigation capabilities. Agents may summarize telemetry or propose remediation; they MUST NOT perform privileged changes outside the approved runbook and authorization. A confirmed incident may create software issues in Forgejo, change requests, customer communications, and post-incident review tasks. The security/ITSM system remains authoritative for its incident record.')
heading('21.3 Lead-to-revenue',2)
add_p('Trigger: a new lead enters CRM. The factory checks deduplication, consent, territory, and required fields. An approved research skill may enrich public company information. Deterministic validators check schema, source freshness, and policy restrictions. A qualification decision is made by the declared rules and/or authorized human reviewer. The factory tracks acquisition expenditure, research cost, human review time, opportunity conversion, recognized revenue, and margin using governed finance and CRM measures.')
heading('21.4 Procure-to-pay',2)
add_p('Trigger: requisition or invoice received. The factory coordinates validation, purchase-order matching, budget and approval checks, supplier status, payment scheduling, execution, and reconciliation. ERP remains authoritative for purchase orders, invoices, ledger, and payment records. Agent extraction or anomaly analysis is a bounded capability. Payment authorization MUST be evaluated independently and the command MUST be issued through the ERP connector with idempotency and reconciliation.')
heading('21.5 Employee equipment request',2)
add_p('Trigger: an employee submits an equipment request. HRIS establishes employment and department context; Authentik provides identity; ERP/procurement and inventory provide authoritative purchase and asset records; ITSM manages the service request; the factory coordinates approvals, stock checks, procurement, imaging, delivery, and asset handover. The employee interacts through the existing portal or a unified workbench, not a disconnected agent chat.')
heading('21.6 Scientific or analytical investigation',2)
add_p('Trigger: an anomaly or hypothesis is raised. PUFE creates competing formulations and gaps. PRT links hypotheses to observation methods, datasets, instruments, assessments, and limitations. Investigations run through approved procedures; analytical outputs become evidence with provenance. The factory can coordinate review and publication but does not replace scientific method, domain expertise, or peer evaluation.')

# 22 project references
heading('22. Reference projects and technology positioning',1)
add_p('The following projects are included because they illustrate selected architectural patterns. Their inclusion is not a product recommendation or adoption decision.')
add_table(['Reference','Useful pattern','Boundary / caution'],[
('GitHub Spec Kit [23]','Structured process templates for specify, plan, tasks, implement, converge; idea assessment and bug-fix processes.','Agent-driven artifact production; not an enterprise policy or process runtime.'),
('PStack [25]','Entry-point router, task-specific playbooks, reusable principles, parallel PR ownership and verification.','Software-engineering focus; instructions rely on agent compliance.'),
('Matt Pocock skills [26]','Composable practices for interrogation, domain modelling, spec/tickets, TDD, implementation, review.','Agent skill package; not deterministic enforcement.'),
('Tessl [27]','Skill/rule/plugin registry, versioning, hooks, skill evaluation, triggered coding factory loops.','Product-specific; current factory examples are software-focused.'),
('Attractor [28]','DOT-based graph workflow specification; conditional routing, parallelism, human gates, validation.','Workflow graph reference; not enterprise record ownership or full policy governance.'),
('CXDB [29]','Immutable turn DAG, branching, content-addressed payloads, typed projections.','Context/session history store; not a semantic PRT knowledge graph.'),
('Temporal [11]','Durable workflow execution and event history.','Workflow runtime reference; does not define enterprise process semantics or policy model.'),
('Kafka / Debezium [9], [10]','Durable event streaming and outbox/CDC patterns.','Integration infrastructure; requires event contracts, ownership, and governance.')],[1.35,2.75,2.45],7.1)

# 23 conformance
heading('23. Conformance profiles and acceptance criteria',1)
add_p('A system claiming conformance to this experimental specification MUST identify the profile and requirements it implements. The following levels are proposed for evaluation; they are not an external certification scheme.')
add_table(['Profile','Required capability set','Minimum evidence'],[
('EF-0: Auditable foundation','Identity, source records, work items, append-preserving audit, process/version IDs, manual work dispatch.','Trace one request through identity, process, state changes and result.'),
('EF-1: Deterministic process control','Versioned process definitions, deterministic routing/policy, durable state, timers, retries, exception paths.','Replay test with same recorded inputs and policy yields same control decisions.'),
('EF-2: Governed capability execution','Capability registry, connector contracts, execution gateway, scoped human/service/agent principals, output validation.','Prove denied actions cannot be committed by unqualified executor.'),
('EF-3: Enterprise integration','ERP/CRM/HRIS/Forgejo/ITSM integration, event normalization, identity mapping, reconciliation, BI data flow.','End-to-end cross-system business process with duplicate/out-of-order/failure tests.'),
('EF-4: Measured improvement','Evaluation harness, baselines, shadow/canary, promotion/rollback, unit economics and outcome attribution.','Demonstrate safe promotion of a versioned improvement with measured benefit and guardrail evidence.')],[1.45,2.65,2.45],7.15)
heading('23.1 Core acceptance tests',2)
for x in [
'LLM provider outage: the control plane continues to receive events, run deterministic tasks, enforce policies, record audit, and wait safely for unavailable capabilities.',
'Duplicate event: one business event delivered multiple times produces no duplicate irreversible effect.',
'Out-of-order event: the process does not regress an authoritative state based only on stale event arrival.',
'Policy denial: an agent cannot bypass a denied operation through an alternate connector path.',
'Unauthorized approver: a user with application access but without relevant business authority cannot approve a transaction.',
'Agent regression: a new skill/model version is held in shadow or limited deployment until evaluation gates pass.',
'External system divergence: reconciliation detects mismatch between factory projection and source-system record.',
'Audit reconstruction: an auditor can trace a business outcome to trigger, process version, task, principal, policy decision, tool call, target transaction, and evidence.',
'Cost attribution: process-level direct and allocated costs can be reconciled against resource usage and validated outcomes.',
'Problem re-framing: PUFE preserves the original request, competing formulations, assumptions, evidence, and authorization history.'
]: bullet(x)

# 24 roadmap
heading('24. Recommended learning, research, and adoption sequence',1)
add_p('The architecture SHOULD be developed through controlled experiments rather than a broad first deployment. The learning sequence should reveal state, event, policy, capability, and economics independently before the system is expanded across departments.')
add_table(['Stage','Learning / design objective','Representative experiment'],[
('1. Work semantics','States, events, commands, activities, policies, resources, outcomes.','Model a manual invoice process without AI.'),
('2. Deterministic workflow','State transitions, timers, retries, idempotency, durable history.','Build a deterministic invoice workflow with duplicate events and worker restarts.'),
('3. Decision and policy','Decision tables, policy evaluation, authorization.','Apply invoice thresholds and segregation-of-duties rules.'),
('4. Specification and requirements','SDD, acceptance criteria, traceability, change control.','Specify a small feature and verify implementation against its contract.'),
('5. Capability packages','Skills, scripts, schemas, references, tool permissions, evaluation.','Compare a task without a skill, with a skill, and with skill plus deterministic validators.'),
('6. Agent harness','Context, tools, session identity, sandbox, result contracts.','Allow an agent to inspect and propose but deny payment or approval authority.'),
('7. Integration fabric','Connectors, CloudEvents, API commands, webhooks, CDC, reconciliation.','Integrate a source application and a workflow consumer with failure injection.'),
('8. Enterprise identity and context','Human/service/agent identities, canonical IDs, authority and domain ownership.','Correlate employee records across HRIS, identity provider and Forgejo.'),
('9. BI and economic observability','Warehouse, metric catalogue, process and cost measures.','Measure cost per validated outcome rather than task count.'),
('10. Experimentation and promotion','Evaluation, shadow, canary, guardrails, rollback.','Compare two skill/process versions against the same cases and promote only if gates pass.'),
('11. Multi-department factory','Federated process owners, cross-system workflows, service objectives.','Run procure-to-pay or employee equipment fulfilment end to end.')],[1.2,2.6,2.75],7.05)
heading('24.1 Suggested initial vertical slice',2)
add_p('The first vertical slice SHOULD be a small lead-qualification or invoice-verification process. It should contain deterministic rules, one human approval, one system connector, one optional agent capability, output validation, audit, and cost measurement. The baseline must operate with no LLM. The agent-assisted version is added only after the deterministic baseline is tested. Version A and Version B are compared on correctness, exceptions, review time, latency, unit cost, compliance, and business outcome.')

# 25 open issues
heading('25. Open design questions and unresolved decisions',1)
add_table(['Question','Why it remains open'],[
('What is the exact relationship and naming between DPSE and EFE?','The problem-solving environment and enterprise execution fabric are complementary but their final product boundaries and names are not frozen.'),
('Which process runtime should be used or built?','BPMN/DMN/CMMN support, durable execution, case management, replay semantics, portability, and operational burden require evaluation.'),
('What is the canonical event platform?','Kafka, NATS, Redpanda, RabbitMQ, or other technologies have different delivery, persistence, ordering, and operating characteristics.'),
('What is the authoritative data/context store?','Operational projections, PRT ontology, audit history, and analytical data have different query and consistency needs.'),
('Which ERP and CRM are target systems?','Business scope, localization, accounting, tax, workflow, integration and licensing requirements are unspecified.'),
('How are PRT ontology constraints formalized?','Entity identity, RDF/OWL/SHACL versus property graph/relational realization, and temporal semantics need competency tests.'),
('How are economic benefits attributed?','Counterfactuals, allocation methods, margin, avoided cost, quality and risk reduction require domain-owned definitions.'),
('What autonomy tiers are acceptable per risk class?','Finance, security, HR, code, marketing and customer-facing actions carry different consequence profiles.'),
('What are data retention and privacy requirements?','Auditability must coexist with personal-data minimization, retention limits, and deletion obligations.'),
('How are process versions migrated in-flight?','Long-lived workflow instances may outlive the process definition under which they started.'),
('How should cross-system compensation be governed?','Some actions cannot be reversed; business owners must define compensation, exception, and escalation semantics.'),
('What is the initial enterprise scope?','A narrow first domain is needed to validate architecture without creating an unbounded integration programme.')],[2.3,4.25],7.2)

heading('26. Limitations and claims not made',1)
for x in [
'This specification does not guarantee that all enterprise processes can be fully automated or precisely modelled.',
'It does not claim that deterministic control makes probabilistic reasoning deterministic.',
'It does not claim that audit logs alone establish correctness, compliance, or absence of misuse.',
'It does not claim that every business benefit can be causally attributed with certainty.',
'It does not claim that the proposed ontology is complete or formally validated across all domains.',
'It does not claim that one product or vendor implements the architecture end to end.',
'It does not treat employee behaviour, organizational incentives, legal judgment, or professional accountability as reducible to workflow code.',
'It does not specify a final wire protocol, canonical data schema, or implementation language.'
]: bullet(x)
add_p('The system can systematically search for ambiguity, missing evidence, inconsistent requirements, hidden dependencies, and alternative formulations. It cannot guarantee exhaustive identification of unknown unknowns. It MUST represent residual uncertainty and the coverage limitations of its investigations.')

# 27 conclusions
heading('27. Conclusion',1)
add_p('The proposed Enterprise Factory is a deterministic, policy-governed execution fabric embedded in the organization’s existing systems and workforce. It is not an LLM-driven replacement for business management. Its authority derives from versioned process definitions, explicit policies, accountable owners, scoped identities, validated outputs, durable workflow state, and auditable decisions. Existing ERPs and departmental applications remain authoritative for their domains; the factory coordinates processes across them through supported APIs, events, connectors, and governed projections.')
add_p('Skills and agent harnesses provide bounded procedural and cognitive capabilities. They do not replace workflow semantics or policy enforcement. SDD structures the definition and verification of software changes. BPMN, DMN, and CMMN provide complementary process, decision, and case models. Event-driven integration and durable execution connect enterprise systems. BI and analytical platforms measure organizational and factory outcomes. Experimentation and promotion create a controlled path for improvement.')
add_p('DPSE, PUFE, and PRT provide the problem-solving complement: establish what should be solved, preserve competing formulations, assess claims and evidence, investigate gaps, discover candidate solutions, and support decisions. The enterprise context model describes the organization’s operational entities; PRT describes the system’s understanding of problems. These models are related but must not be collapsed into one undifferentiated graph.')
add_p('The defining test of the architecture is not how many agents it can run. It is whether the organization can explain what work was performed, why it was eligible, who or what performed it, under which authority, with which evidence, at what cost, and with what validated business outcome—and whether the factory can improve that result without surrendering control to probabilistic components.')

# Appendices
heading('Appendix A. PRT ontology reference',1)
heading('A.1 Entity families',2)
add_table(['Family','Entities'],[
('Problem and situation','ProblemCase, SituationOfConcern, SituationRepresentation, Context, Boundary, ContextEntity.'),
('Actors and perspectives','Actor, Stakeholder, StakeholderPosition.'),
('Source and semantics','SourceArtifact, SourceFragment, CommunicativeAct, Interpretation, SemanticElement.'),
('Knowledge and evidence','Proposition, Assertion, EvidenceItem, Observation, EvidenceAssessment, Argument, EpistemicAssessment, Inference.'),
('Intent and restriction','Need, Goal, Objective, ValuePreference, SuccessCriterion, Requirement, Constraint, NonGoal.'),
('Model and formulation','ProblemFormulation, FormulationRevision, CausalModel, CausalHypothesis, FormalModel, CandidateIntervention.'),
('Inquiry','KnowledgeGap, Question, InquiryPlan, Investigation, InvestigationResult, InquiryBranch, BranchReconciliation.'),
('Governance','FormulationDecision, Authorization, ReadinessAssessment, AcceptedRisk.'),
('Lifecycle/provenance','Activity, RelationshipClaim, ContradictionAssessment, ConflictAssessment, Justification, SupportSet, Revision, StatusTransition, DependencyRecord, InvalidationRecord.')],[1.5,5.0],7.4)
heading('A.2 Relationship families',2)
add_table(['Family','Representative predicates'],[
('Context/structure','containsSituation, represents, situatedWithin, hasBoundary, partOf, includes, excludes, affects.'),
('Semantics/provenance','interprets, expresses, assertedBy, derivedFrom, generatedBy, usedBy, wasRevisedFrom.'),
('Epistemic/argument','supports, challenges, refutes, undercuts, assumes, inferredFrom, qualifies, rebuts.'),
('Intent/normative','motivatedBy, seeksToAchieve, measuredBy, satisfies, constrainedBy, conflictsWith, prioritizedOver.'),
('Causal/explanatory','causes, contributesTo, mediates, moderates, correlatesWith, explains.'),
('Inquiry/lifecycle','identifiesGap, asksAbout, investigates, produces, updates, supersedes, invalidates, branchesFrom, mergesInto.')],[1.5,5.0],7.4)
heading('A.3 Epistemic and temporal fields',2)
add_p('Epistemic assessment SHOULD record subject proposition, scope, assessor, method, evidence references, assessment result, limitations, assessed_at, and review triggers. Time-sensitive records SHOULD distinguish valid_time and recorded_time, and SHOULD capture occurred_at, observed_at, and source_time when relevant. Proposition identity MUST include material semantic qualifiers; raw sentence hashes MUST NOT be treated as semantic identity.')
heading('A.4 Identity rules',2)
for x in [
'Every persistent entity MUST have a stable identifier independent of mutable display text.',
'Source fragments MUST be identified against an exact source artifact version and locator.',
'An assertion is a distinct communicative event even when it repeats an existing proposition.',
'An assessment is a distinct record; reassessment creates a new assessment rather than overwriting the old one.',
'A formulation retains a stable identity across revisions; each immutable revision has its own identity.',
'Similarity MUST NOT be treated as identity. Merges and equivalence decisions MUST preserve lineage.',
'Derivation and formulation lineage graphs MUST be acyclic; causal models may include feedback cycles where meaningful.'
]: bullet(x)

heading('Appendix B. Illustrative process-definition contract',1)
add_p('The following YAML is illustrative. It is not a finalized schema and does not select a particular workflow engine.')
code('''process:
  id: procure-to-pay.invoice-verification
  version: 1.0.0
  owner: finance-operations
  purpose: Validate invoices and route them for authorized payment
  trigger:
    event_types:
      - com.enterprise.erp.invoice.received
  input_contract: contracts/invoice-intake.schema.json
  output_contract: contracts/invoice-disposition.schema.json
  authority:
    source_of_truth: erp
    factory_owns: workflow_state
  policies:
    - finance.invoice.validation.v3
    - finance.payment.approval.v5
  activities:
    - id: extract
      capability: invoice.extract
      executor_policy: approved-capability-only
    - id: validate
      capability: invoice.validate
      executor_policy: deterministic-preferred
    - id: match_purchase_order
      capability: erp.po.match
    - id: approval
      decision_model: finance.invoice.approval.dmn
      human_approval_required_when: amount_exceeds_threshold
    - id: release_payment
      capability: erp.payment.release
      authorization_required: true
      idempotency_key: invoice_id + payment_instruction_id
  exceptions:
    - invalid_document
    - po_mismatch
    - insufficient_budget
    - duplicate_invoice
    - target_system_unavailable
  completion:
    require_target_confirmation: true
    require_reconciliation_reference: true
  observability:
    metrics:
      - cost_per_validated_invoice
      - end_to_end_cycle_time
      - exception_rate
      - payment_error_rate''')

heading('Appendix C. Illustrative work and event contracts',1)
heading('C.1 Work item envelope',2)
code('''work_item:
  id: work-opaque-id
  enterprise_id: enterprise-opaque-id
  process_instance_id: instance-opaque-id
  process_definition: { id: process-id, version: 1.2.0 }
  task_id: invoice.validate
  business_object_refs:
    - { system: erp, type: Invoice, id: INV-1042 }
  initiator:
    principal_id: employee-or-service-id
  executor:
    capability_id: invoice.validate
    executor_class: deterministic_function
  authorization_context:
    policy_versions: [finance.invoice.validation.v3]
    approval_refs: []
  input_ref: artifact://input/sha256:...
  output_contract: schema://invoice-validation/1
  correlation_id: correlation-opaque-id
  causation_id: event-opaque-id''')
heading('C.2 Normalized event envelope',2)
code('''{
  "specversion": "1.0",
  "id": "event-opaque-id",
  "source": "erp/instance-01",
  "type": "com.enterprise.erp.invoice.received",
  "subject": "invoice/INV-1042",
  "time": "2026-12-10T10:15:30Z",
  "data": {
    "native_event_id": "native-evt-981",
    "schema_version": "erp.invoice.v4",
    "payload_ref": "artifact://payload/sha256:..."
  }
}''')
add_p('The payload reference above is illustrative. Sensitive data SHOULD be stored in appropriately classified storage and referenced by controlled identifier rather than copied indiscriminately into the event bus, traces, or model context.')

heading('Appendix D. Evaluation and promotion record',1)
code('''evaluation:
  capability_id: lead-research.agent
  version: 2.1.0
  task_class: company_research
  baseline_version: 2.0.0
  scenario_suite: evals/company-research-v4
  data_scope: approved-public-and-crm-fields
  results:
    correctness: measured
    evidence_completeness: measured
    policy_violations: measured
    calibration: measured
    cost_per_accepted_result: measured
    human_review_minutes: measured
  guardrails:
    critical_policy_violation: must_equal_zero
    minimum_evidence_coverage: threshold_defined_by_owner
    maximum_unit_cost: threshold_defined_by_owner
  stage: shadow
  decision:
    outcome: pending
    approver: capability-owner
    rationale_ref: artifact://evaluation-report/...
    rollback_target: 2.0.0''')
add_p('Numeric thresholds MUST be established by the process and risk owner. This paper intentionally does not prescribe universal trust scores or pass thresholds.')

heading('Appendix E. Five-domain PRT acceptance scenarios',1)
add_table(['Domain','Example statement','Required representation test'],[
('Software troubleshooting','“The API is slow because PostgreSQL is poorly optimized.”','Separate observed latency, causal hypothesis, proposed intervention, measurement scope, and alternative causes.'),
('Product design','“Users abandon onboarding; redesign it to be simpler.”','Separate user behaviour, product-team assertion, user need, success criterion, regulatory constraints, and competing user-experience hypotheses.'),
('Organizational strategy','“Reduce operating costs by 20% without layoffs or service degradation.”','Represent stakeholder positions, objectives, constraints, feasibility, conflicts, and outcome trade-offs.'),
('Scientific investigation','“Does intervention X reduce outcome Y under conditions Z?”','Represent hypothesis, variables, operational definitions, sample, protocol, observations, uncertainty, and inference.'),
('Constrained optimization','“Maximize returns within budget and risk limits.”','Represent decision variables, objective function, constraints, parameters, feasible region, candidate solutions, sensitivity, and model risk.')],[1.35,2.3,2.85],7.1)
add_p('The ontology passes this test only if it can answer competency questions about source, evidence, assumptions, competing formulations, unresolved gaps, dependencies, temporal validity, and decision readiness without flattening the domain-specific model.')

heading('Appendix F. Suggested competency questions',1)
for x in [
'What is the original request, and which exact source fragments support each extracted interpretation?',
'Which proposition is asserted, assumed, hypothesized, inferred, or concluded, and in which context?',
'Which evidence supports or challenges a proposition, using which method and scope?',
'Which assumptions are required by each support set or formulation?',
'Which competing formulations remain viable, and what evidence distinguishes them?',
'Which stakeholders hold materially different positions or value preferences?',
'Which gaps could change the next decision, and what is the expected cost of investigating them?',
'What did the system know at a historical time, and what is its current understanding of that time?',
'Which conclusions and decisions depend on a changed proposition or invalidated evidence?',
'Which dependent justifications remain valid through alternative support paths?',
'Which workflow definition, policy, skill, model, and connector versions were used for an execution?',
'Which principal initiated, executed, authorized, and approved a consequential action?',
'What did the process cost, what validated outcome did it produce, and what baseline supports the comparison?',
'What candidate improvement was tested, what guardrails were applied, and who authorized promotion?'
]: numbered(x)

heading('References',1)
refs=[
('[1]','Bradner, S. “Key words for use in RFCs to Indicate Requirement Levels.” RFC 2119, BCP 14, March 1997.','https://www.rfc-editor.org/rfc/rfc2119'),
('[2]','Leiba, B. “Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words.” RFC 8174, BCP 14, May 2017.','https://www.rfc-editor.org/rfc/rfc8174'),
('[3]','ISO/IEC/IEEE 29148:2018. Systems and software engineering — Life cycle processes — Requirements engineering. ISO, 2018; reviewed and confirmed 2024.','https://www.iso.org/standard/72089.html'),
('[4]','ISO/IEC/IEEE DIS 29148, Edition 3. Draft International Standard under development as of 10 December 2026; not a published International Standard.','https://www.iso.org/standard/94091.html'),
('[5]','Object Management Group. Business Process Model and Notation (BPMN), Version 2.0.2. Formal specification.','https://www.omg.org/spec/BPMN/2.0.2'),
('[6]','Object Management Group. Decision Model and Notation (DMN), Version 1.6. Formal specification, September 2026. Version 1.7 was listed as beta at the research date.','https://www.omg.org/spec/DMN/1.6'),
('[7]','Object Management Group. Case Management Model and Notation (CMMN), Version 1.1.','https://www.omg.org/spec/CMMN/1.1'),
('[8]','Cloud Native Computing Foundation. CloudEvents Specification.','https://github.com/cloudevents/spec'),
('[9]','Apache Software Foundation. Apache Kafka Documentation: Introduction and Event Streaming.','https://kafka.apache.org/documentation/'),
('[10]','Debezium. Outbox Event Router Documentation.','https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html'),
('[11]','Temporal Technologies. Durable Execution, Workflow Event History, and Workflows Documentation.','https://docs.temporal.io/durable-execution'),
('[12]','W3C. PROV-O: The PROV Ontology. W3C Recommendation, 30 April 2013.','https://www.w3.org/TR/prov-o/'),
('[13]','W3C. OWL 2 Web Ontology Language Document Overview, Second Edition. W3C Recommendation, 11 December 2012.','https://www.w3.org/TR/owl-overview/'),
('[14]','W3C. Shapes Constraint Language (SHACL). W3C Recommendation.','https://www.w3.org/TR/shacl/'),
('[15]','Hu, V. C., et al. NIST SP 800-162: Guide to Attribute Based Access Control (ABAC) Definition and Considerations. NIST, updated 2019.','https://csrc.nist.gov/pubs/sp/800/162/upd2/final'),
('[16]','Autio, C., et al. NIST AI 600-1: Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. NIST, 26 July 2024.','https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence'),
('[17]','OWASP GenAI Security Project. Top 10 for Agentic Applications 2026.','https://genai.owasp.org/top-10-for-agentic-applications-2026/'),
('[18]','Cloud Native Computing Foundation. OpenTelemetry Documentation: Signals (traces, metrics, logs, baggage).','https://opentelemetry.io/docs/concepts/signals/'),
('[19]','Forgejo Project. Webhooks Documentation (latest documentation at research date).','https://forgejo.org/docs/latest/user/repository/webhooks/'),
('[20]','Frappe Framework. REST API and Webhooks Documentation.','https://docs.frappe.io/framework/user/en/guides/integration/rest_api'),
('[21]','Authentik. OAuth 2.0 / OpenID Connect Provider Documentation.','https://docs.goauthentik.io/add-secure-apps/providers/oauth2/'),
('[22]','Apache Superset. Official Documentation.','https://superset.apache.org/docs/'),
('[23]','GitHub. Spec Kit Documentation and Repository. Specification, planning, tasks, implementation, convergence, bug fixing, and idea assessment.','https://github.github.com/spec-kit/'),
('[24]','Agent Skills. Open Agent Skills Specification. Directory structure, SKILL.md metadata, progressive disclosure, and supporting resources.','https://agentskills.io/specification'),
('[25]','Cursor Plugins. PStack README and /poteto-mode playbook documentation.','https://github.com/cursor/plugins/tree/main/pstack'),
('[26]','Pocock, M. “Skills for Real Engineers.” Public skills repository.','https://github.com/mattpocock/skills'),
('[27]','Tessl. Core Concepts and Factory Documentation. Skills, rules, plugins, evaluations, and triggered workflow loops.','https://docs.tessl.io/introduction-to-tessl/core-concepts'),
('[28]','StrongDM. Attractor Specification: DOT-based pipeline runner for multi-stage AI workflows.','https://github.com/strongdm/attractor'),
('[29]','StrongDM. CXDB: AI Context Store; immutable Turn DAG, content-addressed blob storage, and branchable contexts.','https://github.com/strongdm/cxdb'),
('[30]','ISO/IEC 27001:2022. Information security, cybersecurity and privacy protection — Information security management systems — Requirements.','https://www.iso.org/standard/27001')]
for label,citation,url in refs:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(5); p.paragraph_format.left_indent=Inches(.12); p.paragraph_format.first_line_indent=Inches(-.12)
    r=p.add_run(label+' '); r.bold=True; r.font.color.rgb=RGBColor.from_string(NAVY)
    r=p.add_run(citation+' '); r.font.size=Pt(8.3)
    r=p.add_run(url); r.font.size=Pt(7.8); r.font.color.rgb=RGBColor.from_string(BLUE)
    r.underline=True

heading('Document history',1)
add_table(['Version','Date','Status','Description'],[
('0.1','10 December 2026','Working draft','Initial consolidation of DPSE, PUFE/PRT, SDD, agent skills and harnesses, deterministic Factory Engine, enterprise integration, governance, analytics, economics, experimentation, and reference projects.')],[0.75,1.35,1.35,3.2],7.6)

# Document metadata
props=doc.core_properties
props.title='A Deterministic Enterprise Factory: Reference Architecture'
props.subject='DPSE, PUFE/PRT and policy-governed enterprise factory architecture'
props.author='Architecture Research Working Group'
props.keywords='enterprise factory, deterministic control, agentic engineering, workflow, PRT, PUFE, SDD, ERP, event-driven architecture'
props.comments='Experimental architecture specification; not an issued standard.'

doc.save(DOCX_PATH)
print(DOCX_PATH)
PY
python /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc python - <<'PY'
from docx import Document
p='/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx'
d=Document(p)
print('paras',len(d.paragraphs),'tables',len(d.tables))
print('words',sum(len(x.text.split()) for x in d.paragraphs)+sum(len(c.text.split()) for t in d.tables for row in t.rows for c in row.cells))
print('headings')
for x in d.paragraphs:
    if x.style and x.style.name.startswith('Heading'):
        print(x.style.name, x.text)
PY
```

```unknown
bash -lc cat > /mnt/data/ef_paper_work/add_toc.py <<'PY'
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_LINE_SPACING
p='/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx'
d=Document(p)
paras=d.paragraphs
# locate TOC heading and following placeholder
idx=next(i for i,x in enumerate(paras) if x.text.strip()=='Table of Contents')
toc_heading=paras[idx]
placeholder=paras[idx+1]
# remove placeholder
placeholder._element.getparent().remove(placeholder._element)
# target headings to include
all_heads=[]
for x in d.paragraphs:
    if x.style and x.style.name=='Heading 1':
        title=x.text.strip()
        if (title[:1].isdigit() and '. ' in title) or title.startswith('Appendix ') or title in ('References','Document history'):
            all_heads.append(x)
# add bookmark to each heading
for n,h in enumerate(all_heads, start=100):
    name=f'sec_{n:03d}'
    start=OxmlElement('w:bookmarkStart'); start.set(qn('w:id'),str(n)); start.set(qn('w:name'),name)
    end=OxmlElement('w:bookmarkEnd'); end.set(qn('w:id'),str(n))
    h._p.insert(0,start); h._p.append(end)
# create toc paragraphs and add after the TOC heading in order
anchor=toc_heading._p
for h,n in zip(all_heads, range(100,100+len(all_heads))):
    title=h.text.strip()
    pnew=OxmlElement('w:p')
    pPr=OxmlElement('w:pPr')
    pStyle=OxmlElement('w:pStyle'); pStyle.set(qn('w:val'),'Normal'); pPr.append(pStyle)
    spacing=OxmlElement('w:spacing'); spacing.set(qn('w:after'),'35'); pPr.append(spacing)
    pnew.append(pPr)
    hl=OxmlElement('w:hyperlink'); hl.set(qn('w:anchor'),f'sec_{n:03d}')
    r=OxmlElement('w:r'); rPr=OxmlElement('w:rPr')
    c=OxmlElement('w:color'); c.set(qn('w:val'),'1F5A94'); rPr.append(c)
    sz=OxmlElement('w:sz'); sz.set(qn('w:val'),'17'); rPr.append(sz)
    r.append(rPr)
    t=OxmlElement('w:t'); t.text=title; r.append(t); hl.append(r); pnew.append(hl)
    anchor.addnext(pnew); anchor=pnew
# Add descriptive note after TOC entries
note=OxmlElement('w:p')
pPr=OxmlElement('w:pPr'); pStyle=OxmlElement('w:pStyle'); pStyle.set(qn('w:val'),'SmallNote'); pPr.append(pStyle); note.append(pPr)
r=OxmlElement('w:r'); t=OxmlElement('w:t'); t.text='Select a section title to navigate. The list omits subordinate headings to remain concise.'; r.append(t); note.append(r)
anchor.addnext(note)
d.save(p)
print('Added',len(all_heads),'TOC entries')
PY
python /mnt/data/ef_paper_work/add_toc.py
python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered --emit_pdf
```

```unknown
bash -lc ls -lh /mnt/data/ef_paper_work/rendered | head && echo PAGECOUNT $(find /mnt/data/ef_paper_work/rendered -maxdepth 1 -name 'page-*.png' | wc -l) && ls -lh /mnt/data/ef_paper_work/rendered/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf
```

```unknown
bash -lc cat /home/oai/skills/docx/SKILL.md && printf '\n---PDF SKILL---\n' && cat /home/oai/skills/pdfs/SKILL.md
```

```unknown
bash -lc ls -l /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx /mnt/data/ef_paper_work/build_paper.py /mnt/data/ef_paper_work/rendered | sed -n '1,80p'; python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/rendered')
fs=sorted(p.glob('page-*.png'))
print('page pngs:',len(fs), 'first',fs[0].name if fs else None,'last',fs[-1].name if fs else None)
PY
```

```unknown
bash -lc grep -n '\[31\]\|Figure 1\|Figure 2\|Figure 3\|References\|Superset' /mnt/data/ef_paper_work/build_paper.py | sed -n '1,160p'; grep -n 'ref(' /mnt/data/ef_paper_work/build_paper.py | tail -60
```

```unknown
bash -lc sed -n '1,220p' /mnt/data/ef_paper_work/build_paper.py | sed -n '1,200p'; sed -n '520,650p' /mnt/data/ef_paper_work/build_paper.py; sed -n '770,810p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n '^def figure\|add_picture\|add_page_break\|architecture' /mnt/data/ef_paper_work/build_paper.py | head -60; sed -n '260,340p' /mnt/data/ef_paper_work/build_paper.py; sed -n '1120,1185p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc python - <<'PY'
from PIL import Image
from pathlib import Path
for p in Path('/mnt/data/ef_paper_work/figures').glob('*.png'):
 im=Image.open(p); print(p.name, im.size)
PY
```

```unknown
bash -lc grep -n "^heading('" /mnt/data/ef_paper_work/build_paper.py
```

The full 36-page draft is built and the page-by-page render review is underway. The structure covers the entire discussion: DPSE/PUFE/PRT, the ontology and its temporal/branching behaviour, SDD and agent engineering, the enterprise integration fabric, ERP and identity, BI, audit, economics, evaluation and capability promotion. I found one reference-numbering error and a few diagrams whose labels are too small; I’m correcting those before exporting the final files.

```unknown
bash -lc grep -n -i 'Toulmin\|problem structuring\|discovery\|process mining\|truth maintenance\|dependency-directed\|SOSA\|ontology' /mnt/data/ef_paper_work/build_paper.py | sed -n '1,180p'; sed -n '509,575p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc sed -n '399,455p' /mnt/data/ef_paper_work/build_paper.py; sed -n '725,775p' /mnt/data/ef_paper_work/build_paper.py; sed -n '280,292p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n '^figure(' /mnt/data/ef_paper_work/build_paper.py; sed -n '580,630p' /mnt/data/ef_paper_work/build_paper.py; sed -n '1130,1170p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -in 'axiology\|epistemology\|ontology\|methodology' /mnt/data/ef_paper_work/build_paper.py | head -60
```

```unknown
bash -lc cp /mnt/data/ef_paper_work/build_paper.py /mnt/data/ef_paper_work/build_paper_preqa.py && python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/build_paper.py')
s=p.read_text()
# Make reference architecture diagram more legible by simplifying the graph and keeping the major layers vertical.
start=s.index("diagrams['architecture'] = render_dot('architecture', f'''digraph G {{")
end=s.index("\ndiagrams['work-separation']", start)
new="""diagrams['architecture'] = render_dot('architecture', f'''digraph G {{ rankdir=TB; {common}
graph [nodesep="0.34", ranksep="0.52", fontsize=12];
node [fontsize=11, margin="0.16,0.10"];
edge [fontsize=9.5, penwidth=1.2, arrowsize=0.75];
subgraph cluster_enterprise {{ label="ENTERPRISE SYSTEMS AND PEOPLE"; color="#B5C7D8"; style="rounded";
ERP [label="ERP / finance / procurement"];
HR [label="HRIS / workforce"];
CRM [label="CRM / sales / marketing"];
DEV [label="Forgejo / CI / engineering"];
SEC [label="ITSM / security / monitoring"];
DOC [label="Documents / collaboration"];
{{rank=same; ERP; HR; CRM;}}
{{rank=same; DEV; SEC; DOC;}}
}}
subgraph cluster_fabric {{ label="ENTERPRISE INTEGRATION FABRIC"; color="#73A4D5"; style="rounded";
CONN [label="Versioned connectors\\nAPI / webhook / CDC adapters", fillcolor="#E8F2FF"];
BUS [label="Event transport\\nnormalized envelope + source provenance", fillcolor="#E8F2FF"];
CTX [label="Enterprise context\\ncanonical IDs + authoritative ownership", fillcolor="#E8F2FF"];
CONN -> BUS -> CTX;
}}
subgraph cluster_factory {{ label="ENTERPRISE FACTORY ENGINE"; color="#5FAF9B"; style="rounded";
DEF [label="Process / case / decision definitions"];
CTRL [label="Deterministic control plane\\nstate / schedule / route / authorize", fillcolor="#E7F7F2"];
CAP [label="Capability registry\\npeople / services / scripts / agents / skills"];
EXEC [label="Execution gateway\\nscoped command + result contracts"];
DEF -> CTRL -> CAP -> EXEC;
}}
subgraph cluster_assurance {{ label="CROSS-CUTTING ASSURANCE AND LEARNING"; color="#C9A76B"; style="rounded";
AUD [label="Business audit + provenance"];
TEL [label="Technical telemetry + tracing"];
DATA [label="Warehouse / lakehouse / governed metrics"];
EVAL [label="Evaluation / experiments / promotion"];
AUD -> DATA; TEL -> DATA; DATA -> EVAL;
}}
ERP -> CONN; HR -> CONN; CRM -> CONN; DEV -> CONN; SEC -> CONN; DOC -> CONN;
CTX -> CTRL [label="context references"];
BUS -> CTRL [label="business events"];
EXEC -> ERP [label="authorized commands"];
EXEC -> DEV; EXEC -> SEC; EXEC -> CRM;
CTRL -> AUD; EXEC -> TEL;
EVAL -> DEF [label="approved process revisions"];
}}''')
"""
s=s[:start]+new+s[end:]
# Convert wide horizontal event flow to a vertical, legible diagram.
start=s.index("diagrams['event-integration'] = render_dot('event-integration', f'''digraph G {{")
end=s.index("\ndiagrams['problem-cycle']", start)
new="""diagrams['event-integration'] = render_dot('event-integration', f'''digraph G {{ rankdir=TB; {common}
graph [nodesep="0.32", ranksep="0.42", fontsize=12];
node [fontsize=11, margin="0.16,0.10"];
edge [fontsize=9.5, penwidth=1.2, arrowsize=0.75];
SYS [label="System of record\\ncommits business transaction", fillcolor="#E8F2FF"];
OUTBOX [label="Outbox / webhook / CDC\\nsource event capture"];
BUS [label="Event broker\\nretain / route / replay"];
CON [label="Factory event consumer\\ndeduplicate / validate / correlate"];
WF [label="Workflow instance\\ncorrelated business process", fillcolor="#E7F7F2"];
AUTH [label="Policy + authorization\\ncheck command eligibility"];
CMD [label="Command adapter\\ntarget system API"];
ACK [label="Target response / confirmed event\\ntransaction acknowledgement", fillcolor="#E8F2FF"];
SYS -> OUTBOX -> BUS -> CON -> WF -> AUTH -> CMD;
CMD -> SYS [label="authorized command"];
SYS -> ACK -> BUS [style=dashed, label="confirmed result"];
}}''')
"""
s=s[:start]+new+s[end:]
# Convert wide horizontal improvement loop to a vertical diagram.
start=s.index("diagrams['learning'] = render_dot('learning', f'''digraph G {{")
end=s.index("\n# ---------- Document setup ----------", start)
new="""diagrams['learning'] = render_dot('learning', f'''digraph G {{ rankdir=TB; {common}
graph [nodesep="0.32", ranksep="0.40", fontsize=12];
node [fontsize=11, margin="0.16,0.10"];
edge [fontsize=9.5, penwidth=1.2, arrowsize=0.75];
OBS [label="Operational evidence\\nresults / costs / exceptions"];
IDEA [label="Improvement hypothesis\\nprocess / policy / skill / tool"];
SPEC [label="Candidate version\\nchange + expected benefit"];
EVAL [label="Offline evaluation\\nrepresentative scenarios"];
SH [label="Shadow / canary execution"];
DEC [shape=diamond, label="Promotion gate\\nquality + risk + economics?", fillcolor="#FFF4DD"];
PROM [label="Version promotion\\nowner approval + rollback plan", fillcolor="#E7F7F2"];
REJ [label="Reject / revise / defer"];
OBS -> IDEA -> SPEC -> EVAL -> SH -> DEC;
DEC -> PROM [label="pass"];
DEC -> REJ [label="fail / uncertain"];
PROM -> OBS [style=dashed, label="measure actual impact"];
REJ -> IDEA [style=dashed, label="revise candidate"];
}}''')
"""
s=s[:start]+new+s[end:]
# PRT is a proposal-specific construct, not a claim of an established external theory.
s=s.replace("('PRT','Problem Representation Theory and its ontology; the model of how problem understanding, evidence, assumptions, formulations, dependencies, revisions, and justifications are represented.'),",
"('PRT','Problem Representation Theory: the architecture-specific name used by this specification for its proposed model of problem understanding, evidence, assumptions, formulations, dependencies, revisions, and justifications. It is not claimed to be a pre-existing standards-defined theory.'),")
# Add philosophical perspective framing before the nine PRT dimensions.
s=s.replace("heading('8.3 PRT foundational dimensions',2)\nadd_table(['Dimension','Core contents'],[",
"heading('8.3 PRT foundational dimensions',2)\nadd_p('The PRT design SHOULD make four philosophical perspectives explicit: ontology (what entities and conditions are represented), epistemology (what is known and how it is justified), axiology (whose values and outcomes matter), and methodology (how inquiry is conducted). This four-pillar framing is informed by the problem-structuring-methods literature [33]. PRT uses these perspectives as a design lens; it does not claim that one philosophical position resolves every domain-specific question.')\nadd_table(['Dimension','Core contents'],[")
# Cite problem representation literature and add explicit non-standard caveat.
s=s.replace("add_p('The model SHOULD preserve multiple competing formulations until evidence, decision criteria, and operator authorization justify convergence. A formulation is a hypothesis about what should be investigated, explained, changed, or decided; it is not an immutable definition of reality.')",
"add_p('The model SHOULD preserve multiple competing formulations until evidence, decision criteria, and operator authorization justify convergence. A formulation is a hypothesis about what should be investigated, explained, changed, or decided; it is not an immutable definition of reality. This design draws on research distinguishing problem finding, problem framing, and problem formulating, including deliberate and emergent approaches to developing problem representations [32].')")
# Cite Toulmin on argument structures.
s=s.replace("A conclusion is a proposition produced through a traceable argument or inference. These are different roles and records; they MUST NOT be reduced to one universal “fact” flag.')",
"A conclusion is a proposition produced through a traceable argument or inference. These are different roles and records; they MUST NOT be reduced to one universal “fact” flag. The separation of grounds, warrants, backing, qualifiers, and rebuttals is informed by the argument model developed by Toulmin [36].')")
# Cite Doyle's truth maintenance work.
s=s.replace("A prior decision may require reconsideration; it MUST NOT be silently reversed.')",
"A prior decision may require reconsideration; it MUST NOT be silently reversed. This dependency-directed reassessment model is informed by truth-maintenance research, which records reasons for beliefs and revises dependent conclusions when assumptions change [34].')")
# Fix existing mistaken Superset citation and add ISO 42001 reference.
s=s.replace("product selection remains an enterprise decision [31].", "product selection remains an enterprise decision [22].")
s=s.replace("ISO/IEC 42001 provides an AI management system standard (not included as a technical execution protocol). This paper does not claim conformity to either standard;", "ISO/IEC 42001:2023 specifies requirements for an AI management system [31] (it is not a technical execution protocol). This paper does not claim conformity to either standard;")
# Add scientific observation model note.
s=s.replace("('Provenance and lifecycle','Activity, ProvenanceRecord, Revision, StatusTransition, DependencyRecord, InvalidationRecord, Justification, SupportSet.')],[1.45,5.05],7.4)",
"('Provenance and lifecycle','Activity, ProvenanceRecord, Revision, StatusTransition, DependencyRecord, InvalidationRecord, Justification, SupportSet.')],[1.45,5.05],7.4)\nadd_p('Domain profiles MAY reuse established external vocabularies where they fit. For scientific and sensor-rich investigations, the W3C SOSA/SSN vocabulary provides established concepts for observations, samples, sensors, procedures, and observed properties [37]. Such reuse MUST preserve domain meaning and MUST NOT force every PRT observation into a sensor-centric model.')")
# Cite process mining manifesto.
s=s.replace("performance analysis. The architecture SHOULD distinguish an observed process from its approved normative model;", "performance analysis [35]. The architecture SHOULD distinguish an observed process from its approved normative model;")
# Add new references in numbered sequence.
s=s.replace("('[30]','ISO/IEC 27001:2022. Information security, cybersecurity and privacy protection — Information security management systems — Requirements.','https://www.iso.org/standard/27001')\n]",
"('[30]','ISO/IEC 27001:2022. Information security, cybersecurity and privacy protection — Information security management systems — Requirements.','https://www.iso.org/standard/27001'),\n('[31]','ISO/IEC 42001:2023. Information technology — Artificial intelligence — Management system. International Standard, December 2023.','https://www.iso.org/standard/42001'),\n('[32]','Ananth, P., Baer, M., and Deichmann, D. “Developing Problem Representations in Organizations: A Synthesis across Literatures and an Integrative Framework.” Journal of Management, first published online 12 November 2024; Vol. 51, Issue 6.','https://doi.org/10.1177/01492063241291532'),\n('[33]','Smith, C. M., and Shaw, D. “The characteristics of problem structuring methods: A literature review.” European Journal of Operational Research, 274(2), 403–416, 2019.','https://doi.org/10.1016/j.ejor.2018.05.003'),\n('[34]','Doyle, J. “A Truth Maintenance System.” Artificial Intelligence, 12(3), 231–272, November 1979.','https://doi.org/10.1016/0004-3702(79)90008-0'),\n('[35]','van der Aalst, W. M. P., et al. “Process Mining Manifesto.” In Business Process Management Workshops, Lecture Notes in Business Information Processing, 2011.','https://vdaalst.com/publications/p658.pdf'),\n('[36]','Toulmin, S. E. The Uses of Argument. Cambridge University Press, 1958; updated edition 2003.','https://www.cambridge.org/core/books/the-uses-of-argument/26CF801BC12004587B66778297D5567C'),\n('[37]','W3C. Semantic Sensor Network Ontology (SSN) and Sensor, Observation, Sample, and Actuator (SOSA). W3C Recommendation, 19 October 2017.','https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/')\n]")
p.write_text(s)
print('Updated', p)
PY
python /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n "\[31\]\|\[32\]\|\[33\]\|\[34\]\|\[35\]\|\[36\]\|\[37\]\|SOSA\|Problem Representation Theory" /mnt/data/ef_paper_work/build_paper.py | sed -n '1,100p'; python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered_v2 --emit_pdf
```

```unknown
bash -lc grep -n "ISO/IEC 42001:2023\|Ananth, P\.\|Smith, C\. M\.\|Doyle, J\.\|Process Mining Manifesto\|Toulmin, S\. E\.\|Semantic Sensor" /mnt/data/ef_paper_work/build_paper.py; find /mnt/data/ef_paper_work/rendered_v2 -maxdepth 1 -type f -name 'page-*.png' | wc -l; pdfinfo /mnt/data/ef_paper_work/rendered_v2/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf | head -20
```

```unknown
bash -lc sed -n '1144,1185p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc cat /home/oai/skills/docx/SKILL.md && printf '\n---PDF SKILL---\n' && cat /home/oai/skills/pdfs/SKILL.md
```

```unknown
bash -lc ls -lah /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx /mnt/data/ef_paper_work/build_paper.py /mnt/data/ef_paper_work/rendered_v2 2>/dev/null | sed -n '1,80p'; grep -n "architecture\|refs =\|reference" /mnt/data/ef_paper_work/build_paper.py | head -30
```

```unknown
bash -lc sed -n '1,110p' /mnt/data/ef_paper_work/build_paper.py; grep -n "refs =\|Reference list\|References" /mnt/data/ef_paper_work/build_paper.py | tail -15; sed -n '1110,1230p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -oE '\[[0-9]{1,2}([,–-][0-9]{1,2})?\]' /mnt/data/ef_paper_work/build_paper.py | sort -Vu | tail -20; grep -n "\[3[1-7]\]" /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/build_paper.py')
s=p.read_text()
start=s.index("diagrams['architecture'] = render_dot('architecture', f'''digraph G {{")
end=s.index("\ndiagrams['work-separation']", start)
new="""diagrams['architecture'] = render_dot('architecture', f'''digraph G {{ rankdir=TB; {common}
graph [nodesep=\"0.28\", ranksep=\"0.36\", fontsize=13, splines=ortho];
node [fontsize=12, margin=\"0.18,0.12\", width=5.9];
edge [fontsize=10, penwidth=1.3, arrowsize=0.8];
SYS [label=\"ENTERPRISE SYSTEMS AND PEOPLE\\nERP / HRIS / CRM / Forgejo / ITSM / Security / BI / Employees\", fillcolor=\"#E8F2FF\"];
ID [label=\"IDENTITY AND TRUST\\nHuman, service and agent principals / authentication / delegated authority\"];
INT [label=\"INTEGRATION FABRIC\\nVersioned connectors / APIs / webhooks / CDC / event transport / canonical identifiers\", fillcolor=\"#E8F2FF\"];
DEF [label=\"FACTORY DEFINITION\\nProcess and case models / decision tables / policies / capability package manifests\"];
CTRL [label=\"DETERMINISTIC FACTORY CONTROL\\nIntake / state / schedule / route / authorize / resource allocation\", fillcolor=\"#E7F7F2\"];
EXEC [label=\"EXECUTION AND CAPABILITIES\\nHumans / deterministic services / scripts / APIs / agent harnesses / skills\"];
ASSURE [label=\"ASSURANCE AND OBSERVABILITY\\nBusiness audit / provenance / validation / technical telemetry / reconciliation\", fillcolor=\"#FFF5E5\"];
DATA [label=\"ENTERPRISE DATA AND INTELLIGENCE\\nOperational projections / warehouse or lakehouse / governed metrics / BI / process mining\"];
LEARN [label=\"EXPERIMENTATION AND EVOLUTION\\nEvaluation / controlled experiments / capability promotion / process revision / rollback\", fillcolor=\"#E7F7F2\"];
SYS -> INT [label=\"events and authorized interfaces\"];
ID -> CTRL [label=\"principal and authority context\"];
INT -> CTRL [label=\"normalized events and entity references\"];
DEF -> CTRL [label=\"versioned definitions\"];
CTRL -> EXEC [label=\"bounded work\"];
EXEC -> CTRL [label=\"typed results and outcomes\"];
CTRL -> ASSURE; EXEC -> ASSURE;
SYS -> DATA [label=\"authoritative business data\"];
ASSURE -> DATA [label=\"execution and audit data\"];
DATA -> LEARN [label=\"measured outcomes\"];
LEARN -> DEF [label=\"approved revisions only\"];
}}''')
"""
s=s[:start]+new+s[end:]
# Add missing bibliography items after [30]
needle="('[30]','ISO/IEC 27001:2022. Information security, cybersecurity and privacy protection — Information security management systems — Requirements.','https://www.iso.org/standard/27001')]"
replacement="""('[30]','ISO/IEC 27001:2022. Information security, cybersecurity and privacy protection — Information security management systems — Requirements.','https://www.iso.org/standard/27001'),
('[31]','ISO/IEC 42001:2023. Information technology — Artificial intelligence — Management system. ISO, December 2023.','https://www.iso.org/standard/42001'),
('[32]','Ananth, P., Baer, M., and Deichmann, D. “Developing Problem Representations in Organizations: A Synthesis across Literatures and an Integrative Framework.” Journal of Management, 51(6), first published online 12 November 2024.','https://doi.org/10.1177/01492063241291532'),
('[33]','Smith, C. M., and Shaw, D. “The characteristics of problem structuring methods: A literature review.” European Journal of Operational Research, 274(2), 403–416, 2019.','https://doi.org/10.1016/j.ejor.2018.05.003'),
('[34]','Doyle, J. “A Truth Maintenance System.” Artificial Intelligence, 12(3), 231–272, 1979.','https://doi.org/10.1016/0004-3702(79)90008-0'),
('[35]','van der Aalst, W. et al. “Process Mining Manifesto.” In: Business Process Management Workshops, Lecture Notes in Business Information Processing, 2011.','https://vdaalst.com/publications/p658.pdf'),
('[36]','Toulmin, S. The Uses of Argument. Cambridge University Press, first published 1958; updated edition 2003.','https://www.cambridge.org/core/books/the-uses-of-argument/26CF801BC12004587B66778297D5567C'),
('[37]','W3C. Semantic Sensor Network Ontology (SSN) and Sensor, Observation, Sample, and Actuator (SOSA) Ontology. W3C Recommendation, 19 October 2017.','https://www.w3.org/TR/2017/REC-vocab-ssn-20171019/')]"""
if needle not in s:
    raise SystemExit('Reference insertion needle not found')
s=s.replace(needle,replacement)
p.write_text(s)
print('Updated script; architecture and references updated')
PY
python /mnt/data/ef_paper_work/build_paper.py

```

```unknown
bash -lc rm -rf /mnt/data/ef_paper_work/rendered_final && python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered_final --emit_pdf
```

```unknown
bash -lc ls /mnt/data/ef_paper_work/rendered_final/page-*.png | wc -l; ls -lh /mnt/data/ef_paper_work/rendered_final/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf; ls -lh /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx; python - <<'PY'
from PIL import Image,ImageOps,ImageDraw
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/rendered_final')
files=sorted(p.glob('page-*.png'), key=lambda x:int(x.stem.split('-')[1]))
print('pages',len(files))
# contact sheet 3x3 pages for quick structural review
for group in range((len(files)+8)//9):
    subset=files[group*9:(group+1)*9]
    thumbs=[]
    for f in subset:
        im=Image.open(f).convert('RGB')
        im.thumbnail((340,440))
        canvas=Image.new('RGB',(360,470),'white')
        canvas.paste(im,((360-im.width)//2,20))
        d=ImageDraw.Draw(canvas); d.text((8,4),f.stem,fill='black')
        thumbs.append(canvas)
    sheet=Image.new('RGB',(1080,1410),(220,220,220))
    for i,im in enumerate(thumbs): sheet.paste(im,((i%3)*360,(i//3)*470))
    out=p/f'contact-{group+1}.jpg'; sheet.save(out,quality=90)
    print(out)
PY
```

```unknown
bash -lc grep -n "Table of Contents\|contents =\|Document history" /mnt/data/ef_paper_work/build_paper.py | head -20; sed -n '337,370p' /mnt/data/ef_paper_work/build_paper.py; sed -n '1135,1185p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc sed -n '320,355p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n "insert_toc\|static TOC\|TOC" /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n "^heading(" /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc sed -n '90,180p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc sed -n '180,255p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/build_paper.py')
s=p.read_text()
start=s.index("diagrams['architecture'] = render_dot('architecture', f'''digraph G {{")
end=s.index("\ndiagrams['work-separation']", start)
new="""diagrams['architecture'] = render_dot('architecture', f'''digraph G {{ rankdir=TB; {common}
graph [nodesep=\"0.22\", ranksep=\"0.30\", fontsize=13, splines=ortho];
node [fontsize=12, margin=\"0.16,0.10\", width=6.25];
edge [fontsize=9.5, penwidth=1.2, arrowsize=0.75];
SYS [label=\"ENTERPRISE SYSTEMS AND PEOPLE\\nERP / HRIS / CRM / Forgejo / ITSM / Security / BI / Employees\", fillcolor=\"#E8F2FF\"];
INT [label=\"INTEGRATION FABRIC\\nConnectors / APIs / webhooks / CDC / event transport\", fillcolor=\"#E8F2FF\"];
CTX [label=\"ENTERPRISE CONTEXT\\nCanonical identities / authoritative ownership / cross-system references\"];
DEF [label=\"FACTORY DEFINITION\\nProcess and case models / decision tables / policies / capability manifests\"];
CTRL [label=\"DETERMINISTIC FACTORY CONTROL\\nIntake / state / schedule / route / authorize / allocate resources\", fillcolor=\"#E7F7F2\"];
EXEC [label=\"EXECUTION AND CAPABILITIES\\nHumans / deterministic services / scripts / APIs / agent harnesses and skills\"];
ASSURE [label=\"ASSURANCE AND OBSERVABILITY\\nBusiness audit / provenance / validation / telemetry / reconciliation\", fillcolor=\"#FFF5E5\"];
DATA [label=\"ENTERPRISE DATA AND INTELLIGENCE\\nOperational projections / warehouse or lakehouse / governed metrics / BI / process mining\"];
LEARN [label=\"EXPERIMENTATION AND EVOLUTION\\nEvaluation / controlled experiments / capability promotion / process revision / rollback\", fillcolor=\"#E7F7F2\"];
ID [label=\"IDENTITY AND TRUST\\nHuman / service / agent principals / authentication / delegated authority\", fillcolor=\"#F4F7FB\"];
SYS -> INT -> CTX -> DEF -> CTRL -> EXEC -> ASSURE -> DATA -> LEARN;
ID -> CTRL [style=dashed, constraint=false];
SYS -> DATA [style=dashed, constraint=false];
LEARN -> DEF [style=dashed, constraint=false];
}}''')
"""
s=s[:start]+new+s[end:]
# Add a TOC builder helper after add_table function
needle="""def add_p(text='', style=None, bold_prefix=None, italic=False, color=None, align=None):
"""
helper="""def add_toc_table(entries):
    # Two balanced columns of compact section/page references; borders intentionally omitted.
    t = doc.add_table(rows=0, cols=4)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    widths = [2.88, 0.30, 2.88, 0.30]
    pairs = []
    it = iter(entries)
    while True:
        a = next(it, None)
        if a is None: break
        b = next(it, None)
        pairs.append((a, b))
    for left, right in pairs:
        cells = t.add_row().cells
        for i,w in enumerate(widths): cells[i].width = Inches(w)
        prevent_row_split(t.rows[-1])
        for j,item in enumerate((left,right)):
            title, page = item if item else ('','')
            cells[j*2].text = ''
            para = cells[j*2].paragraphs[0]
            para.paragraph_format.space_after = Pt(0)
            para.paragraph_format.space_before = Pt(0)
            para.paragraph_format.line_spacing = 1.0
            rr = para.add_run(title)
            rr.font.name='Noto Sans'; rr.font.size=Pt(7.4); rr.font.color.rgb=RGBColor.from_string(DARK)
            cells[j*2+1].text = ''
            pp = cells[j*2+1].paragraphs[0]
            pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            pp.paragraph_format.space_after = Pt(0); pp.paragraph_format.space_before = Pt(0); pp.paragraph_format.line_spacing=1.0
            rp = pp.add_run(str(page))
            rp.font.name='Noto Sans'; rp.font.size=Pt(7.4); rp.bold=True; rp.font.color.rgb=RGBColor.from_string(BLUE)
        for cell in cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell, top=18, start=35, bottom=18, end=35)
    tblPr=t._tbl.tblPr
    borders=OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el=OxmlElement('w:'+edge); el.set(qn('w:val'),'nil'); borders.append(el)
    tblPr.append(borders)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
    return t

"""
if needle not in s: raise SystemExit('add_p marker missing')
s=s.replace(needle,helper+needle)
# Replace TOC stub with actual entries
old="""heading('Table of Contents',1)
add_p('The contents list is generated as a navigable static index in the editable document. Page numbers may shift when the document is edited; use the document headings and navigation links as the stable reference.')
# We will insert static TOC after creation with helper.
"""
newtoc="""heading('Table of Contents',1)
add_p('Section titles and page references for draft 0.1. Page numbers are static and should be refreshed when material is added or removed.', style='Small Note')
toc_entries = [
('1. Introduction',4),('2. Purpose, scope, objectives, and non-goals',4),
('3. Foundational model and mental models',5),('4. Terminology',6),
('5. Architectural principles and invariants',7),('6. Specification, process, policy, skill, harness, factory',9),
('7. Skills, capability packages, harnesses, playbooks',10),('8. DPSE, PUFE, and PRT',12),
('9. DPSE engines and methodology intelligence',15),('10. Enterprise Factory reference architecture',16),
('11. Enterprise context and data ownership',17),('12. Enterprise integration and events',18),
('13. Process definition and execution semantics',20),('14. Capability registry and execution boundary',21),
('15. Identity, authorization, and security governance',22),('16. Assurance, audit, provenance, observability',23),
('17. Data platform, BI, and enterprise intelligence',24),('18. Economic observability and business value',25),
('19. Experimentation, evaluation, trust, promotion',26),('20. 24/7 operating model and reliability',28),
('21. Representative enterprise process threads',29),('22. Reference projects and technology positioning',29),
('23. Conformance profiles and acceptance criteria',30),('24. Learning, research, and adoption sequence',31),
('25. Open design questions',32),('26. Limitations and claims not made',32),
('27. Conclusion',33),('Appendix A. PRT ontology reference',33),
('Appendix B. Process-definition contract',34),('Appendix C. Work and event contracts',35),
('Appendix D. Evaluation and promotion record',36),('Appendix E. Five-domain PRT scenarios',36),
('Appendix F. Competency questions',37),('References',37)]
add_toc_table(toc_entries)
"""
if old not in s: raise SystemExit('TOC stub missing')
s=s.replace(old,newtoc)
# Remove trailing Document history page (cover already identifies version/date/status)
start=s.index("heading('Document history',1)")
end=s.index("\n# Document metadata", start)
s=s[:start]+"# Document history is captured in the cover metadata for this initial draft.\n"+s[end:]
p.write_text(s)
print('Updated architecture figure, added TOC, removed isolated history page')
PY
python /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc rm -rf /mnt/data/ef_paper_work/rendered_final2 && python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered_final2 --emit_pdf && ls /mnt/data/ef_paper_work/rendered_final2/page-*.png | wc -l
```

```unknown
bash -lc python - <<'PY'
from PIL import Image,ImageDraw
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/rendered_final2')
files=sorted(p.glob('page-*.png'), key=lambda x:int(x.stem.split('-')[1]))
for group in range((len(files)+8)//9):
    subset=files[group*9:(group+1)*9]
    sheet=Image.new('RGB',(1080,1410),(220,220,220))
    for i,f in enumerate(subset):
        im=Image.open(f).convert('RGB'); im.thumbnail((340,440))
        canvas=Image.new('RGB',(360,470),'white'); canvas.paste(im,((360-im.width)//2,20))
        ImageDraw.Draw(canvas).text((8,4),f.stem,fill='black')
        sheet.paste(canvas,((i%3)*360,(i//3)*470))
    out=p/f'contact-{group+1}.jpg'; sheet.save(out,quality=90); print(out)
PY
```

```unknown
bash -lc PDF=/mnt/data/ef_paper_work/rendered_final2/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf; pdftotext -layout "$PDF" /mnt/data/ef_paper_work/rendered_final2/text.txt; python - <<'PY'
from pathlib import Path
text=Path('/mnt/data/ef_paper_work/rendered_final2/text.txt').read_text()
pages=text.split('\f')
for i,p in enumerate(pages,1):
    if not p.strip(): continue
    hits=[]
    for line in p.splitlines():
        t=line.strip()
        if t.startswith(tuple(f'{n}. ' for n in range(1,28))) or t.startswith('Appendix ') or t.startswith('References'):
            if len(t)<100: hits.append(t)
    if hits: print(i, ' | '.join(hits[:8]))
print('pages',len([p for p in pages if p.strip()]))
PY
```

```unknown
bash -lc sed -n '850,890p' /mnt/data/ef_paper_work/build_paper.py; sed -n '500,610p' /mnt/data/ef_paper_work/build_paper.py; sed -n '728,855p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/build_paper.py')
s=p.read_text()
# Correct TOC page references based on final rendered page map.
fixes={
"('1. Introduction',4)":"('1. Introduction',3)",
"('6. Specification, process, policy, skill, harness, factory',9)":"('6. Specification, process, policy, skill, harness, factory',8)",
"('8. DPSE, PUFE, and PRT',12)":"('8. DPSE, PUFE, and PRT',11)",
"('10. Enterprise Factory reference architecture',16)":"('10. Enterprise Factory reference architecture',15)",
"('13. Process definition and execution semantics',20)":"('13. Process definition and execution semantics',19)",
"('15. Identity, authorization, and security governance',22)":"('15. Identity, authorization, and security governance',21)",
"('18. Economic observability and business value',25)":"('18. Economic observability and business value',24)",
"('27. Conclusion',33)":"('27. Conclusion',32)",
}
for old,new in fixes.items():
    if old not in s: raise SystemExit(f'missing: {old}')
    s=s.replace(old,new)
p.write_text(s)
print('TOC page numbers corrected')
PY
python /mnt/data/ef_paper_work/build_paper.py
rm -rf /mnt/data/ef_paper_work/rendered_release && python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered_release --emit_pdf

```

```unknown
bash -lc PDF=/mnt/data/ef_paper_work/rendered_release/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf; pdftotext -layout "$PDF" /mnt/data/ef_paper_work/rendered_release/text.txt; python - <<'PY'
from pathlib import Path
pages=Path('/mnt/data/ef_paper_work/rendered_release/text.txt').read_text().split('\f')
for n,p in enumerate(pages,1):
 if not p.strip(): continue
 hits=[]
 for line in p.splitlines():
  t=line.strip()
  if any(t.startswith(f'{i}. ') for i in range(1,28)) or t.startswith('Appendix ') or t.startswith('References'):
   if len(t)<100: hits.append(t)
 if hits: print(n,' | '.join(hits[:7]))
print('page_count',sum(bool(p.strip()) for p in pages))
PY

```

```unknown
bash -lc python - <<'PY'
from PIL import Image,ImageDraw
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/rendered_release')
files=sorted(p.glob('page-*.png'), key=lambda x:int(x.stem.split('-')[1]))
for group in range((len(files)+8)//9):
    sheet=Image.new('RGB',(1080,1410),(220,220,220))
    for i,f in enumerate(files[group*9:(group+1)*9]):
        im=Image.open(f).convert('RGB'); im.thumbnail((340,440))
        canvas=Image.new('RGB',(360,470),'white'); canvas.paste(im,((360-im.width)//2,20))
        ImageDraw.Draw(canvas).text((8,4),f.stem,fill='black')
        sheet.paste(canvas,((i%3)*360,(i//3)*470))
    out=p/f'contact-{group+1}.jpg'; sheet.save(out,quality=90)
    print(out)
PY

```

```unknown
bash -lc python /home/oai/skills/docx/scripts/a11y_audit.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --out_json /mnt/data/ef_paper_work/a11y_report.json || true; cat /mnt/data/ef_paper_work/a11y_report.json | sed -n '1,240p';
```

```unknown
bash -lc grep -n "def figure\|add_picture" /mnt/data/ef_paper_work/build_paper.py | head -20; grep -n "add_toc_table" -A50 /mnt/data/ef_paper_work/build_paper.py | head -60
```

```unknown
bash -lc grep -n "doc.add_table" /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc sed -n '285,325p' /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n "^code(\|^callout(" /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc grep -n "callout(" /mnt/data/ef_paper_work/build_paper.py
```

```unknown
bash -lc python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/build_paper.py')
s=p.read_text()
# Add TOC header row after table initialization
old="""    t = doc.add_table(rows=0, cols=4)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    widths = [2.88, 0.30, 2.88, 0.30]
    pairs = []
"""
new="""    t = doc.add_table(rows=0, cols=4)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    widths = [2.88, 0.30, 2.88, 0.30]
    header_cells = t.add_row().cells
    set_repeat_table_header(t.rows[0])
    for i, (label, width) in enumerate(zip(('Section', 'Page', 'Section', 'Page'), widths)):
        header_cells[i].width = Inches(width)
        header_cells[i].text = ''
        hp = header_cells[i].paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT if i in (1, 3) else WD_ALIGN_PARAGRAPH.LEFT
        hp.paragraph_format.space_after = Pt(0); hp.paragraph_format.space_before = Pt(0)
        hr = hp.add_run(label); hr.font.name='Noto Sans'; hr.font.size=Pt(7.2); hr.bold=True; hr.font.color.rgb=RGBColor.from_string(BLUE)
        set_cell_margins(header_cells[i], top=10, start=35, bottom=10, end=35)
    pairs = []
"""
if old not in s: raise SystemExit('TOC table helper marker missing')
s=s.replace(old,new)
# Replace code helper function with a paragraph-based accessible code block
start=s.index("def code(text):")
end=s.index("\ndef callout",start)
newcode="""def code(text):
    # Use a semantically appropriate paragraph, not a layout table.
    p=doc.add_paragraph(style='Code Block')
    p.paragraph_format.space_before=Pt(3)
    p.paragraph_format.space_after=Pt(6)
    p.paragraph_format.keep_together=True
    pPr=p._p.get_or_add_pPr()
    shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'F1F4F7'); pPr.append(shd)
    borders=OxmlElement('w:pBdr')
    for edge in ('top','left','bottom','right'):
        el=OxmlElement('w:'+edge); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'4'); el.set(qn('w:color'),'D5DDE6'); borders.append(el)
    pPr.append(borders)
    r=p.add_run(text); r.font.name='DejaVu Sans Mono'; r.font.size=Pt(7.2)
    return p
"""
s=s[:start]+newcode+s[end:]
# Replace figure helper to give each image alt text from its caption
old="""def figure(path, caption, width=6.5):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(1)
    p.add_run().add_picture(str(path), width=Inches(width))
    c=doc.add_paragraph(caption, style='Caption Small'); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
"""
new="""def figure(path, caption, width=6.5):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(1)
    inline = p.add_run().add_picture(str(path), width=Inches(width))
    # Use the authored figure caption as meaningful alternative text.
    description = re.sub(r'^Figure \\d+\\.\\s*', '', caption).strip()
    inline._inline.docPr.set('descr', description)
    inline._inline.docPr.set('title', caption.split('.')[0])
    c=doc.add_paragraph(caption, style='Caption Small'); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
"""
if old not in s: raise SystemExit('figure helper marker missing')
s=s.replace(old,new)
p.write_text(s)
print('Added figure alt text, TOC column headers, and semantic code paragraphs')
PY
python /mnt/data/ef_paper_work/build_paper.py
rm -rf /mnt/data/ef_paper_work/rendered_release2 && python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered_release2 --emit_pdf
python /home/oai/skills/docx/scripts/a11y_audit.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --out_json /mnt/data/ef_paper_work/a11y_report2.json || true
cat /mnt/data/ef_paper_work/a11y_report2.json
```

```unknown
bash -lc ls /mnt/data/ef_paper_work/rendered_release2/page-*.png | wc -l; pdfinfo /mnt/data/ef_paper_work/rendered_release2/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf | grep -E 'Pages|Page size|File size'; pdftotext -layout /mnt/data/ef_paper_work/rendered_release2/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf /mnt/data/ef_paper_work/rendered_release2/text.txt; python - <<'PY'
from pathlib import Path
pages=Path('/mnt/data/ef_paper_work/rendered_release2/text.txt').read_text().split('\f')
for n,p in enumerate(pages,1):
 if not p.strip(): continue
 hits=[]
 for line in p.splitlines():
  t=line.strip()
  if any(t.startswith(f'{i}. ') for i in range(1,28)) or t.startswith('Appendix ') or t.startswith('References'):
   if len(t)<100: hits.append(t)
 if hits: print(n,' | '.join(hits[:5]))
print('page_count',sum(bool(p.strip()) for p in pages))
PY
```

```unknown
bash -lc python - <<'PY'
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/build_paper.py')
s=p.read_text()
old="('7. Skills, capability packages, harnesses, playbooks',10)"
new="('7. Skills, capability packages, harnesses, playbooks',9)"
if old not in s: raise SystemExit('missing toc entry')
p.write_text(s.replace(old,new))
PY
python /mnt/data/ef_paper_work/build_paper.py
rm -rf /mnt/data/ef_paper_work/rendered_final && python /home/oai/skills/docx/render_docx.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --output_dir /mnt/data/ef_paper_work/rendered_final --emit_pdf
python /home/oai/skills/docx/scripts/a11y_audit.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx --out_json /mnt/data/ef_paper_work/a11y_final.json
cat /mnt/data/ef_paper_work/a11y_final.json

```

```unknown
bash -lc cp /mnt/data/ef_paper_work/rendered_final/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf
rm -rf /mnt/data/ef_paper_work/pdf_render_final
python /home/oai/skills/pdfs/scripts/render_pdf.py /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf --out_dir /mnt/data/ef_paper_work/pdf_render_final --dpi 140
pdfinfo /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf | sed -n '1,20p'
ls -lh /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx /mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf

```

```unknown
bash -lc python - <<'PY'
from PIL import Image,ImageDraw
from pathlib import Path
p=Path('/mnt/data/ef_paper_work/pdf_render_final')
files=sorted([x for x in p.glob('*.png')], key=lambda x:int(''.join(c for c in x.stem if c.isdigit()) or 0))
print('rendered pages',len(files),'examples',[f.name for f in files[:3]])
for group in range((len(files)+8)//9):
    sheet=Image.new('RGB',(1080,1410),(220,220,220))
    for i,f in enumerate(files[group*9:(group+1)*9]):
        im=Image.open(f).convert('RGB'); im.thumbnail((340,440))
        canvas=Image.new('RGB',(360,470),'white'); canvas.paste(im,((360-im.width)//2,20))
        ImageDraw.Draw(canvas).text((8,4),f.name,fill='black')
        sheet.paste(canvas,((i%3)*360,(i//3)*470))
    out=p/f'contact-{group+1}.jpg'; sheet.save(out,quality=90); print(out)
PY
```

```unknown
bash -lc set -e
DOCX=/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx
PDF=/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf
python - <<'PY'
from docx import Document
from pathlib import Path
import re, subprocess
D=Path('/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx')
P=Path('/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf')
doc=Document(D)
text='\n'.join(p.text for p in doc.paragraphs)
for t in doc.tables:
    for row in t.rows:
        text += '\n' + ' | '.join(c.text for c in row.cells)
words=re.findall(r"\b[\w'-]+\b", text)
print('DOCX bytes:',D.stat().st_size)
print('PDF bytes:',P.stat().st_size)
print('Approx words:',len(words))
print('Tables:',len(doc.tables),'Inline images:',len(doc.inline_shapes))
print('Contains normative terms:',all(x in text for x in ['MUST','MUST NOT','SHOULD','MAY']))
print('Reference entries:',len(re.findall(r'\[\d+\]', text[text.find('References'):])) )
print('Alt text entries:',sum(1 for shape in doc.inline_shapes if shape._inline.docPr.get('descr')))
# Extract PDF text and verify markers/pages
out=subprocess.check_output(['pdftotext','-layout',str(P),'-'],text=True)
print('PDF pages:',subprocess.check_output(['pdfinfo',str(P)],text=True).split('Pages:')[1].splitlines()[0].strip())
print('PDF references [37]:', '[37]' in out)
print('PDF last heading:', 'References' in out[-6000:])
print('TOC intro page line:', re.search(r'1\. Introduction\s+3',out).group(0) if re.search(r'1\. Introduction\s+3',out) else 'not matched by text extractor')
PY

```

```unknown
bash -lc grep -nE 'TODO|TBD|PLACEHOLDER|lorem|FIXME' /mnt/data/ef_paper_work/build_paper.py || true; python - <<'PY'
from pathlib import Path
from docx import Document
D=Document('/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx')
# locate the References heading and count following paragraphs containing [n] labels
idx=None
for i,p in enumerate(D.paragraphs):
    if p.text.strip()=='References':
        idx=i; break
print('References heading paragraph index',idx)
if idx is not None:
    entries=[p.text for p in D.paragraphs[idx+1:] if __import__('re').match(r'^\[\d+\]',p.text.strip())]
    print('Reference paragraph entries',len(entries),entries[0][:80],entries[-1][:100])
PY
```

The research paper is ready.

<box border radius="lg" padding={3} gap={3}>
  <box gap={1}>
    **A Deterministic Enterprise Factory**

    <text color="secondary" size="sm">Reference Architecture · EF-ARCH-001 · Draft 0.1</text>
    <row gap={2} wrap="wrap">
      <badge color="success">38 pages</badge>
      <badge>~14,000 words</badge>
      <badge>37 references</badge>
    </row>
  </box>
  <divider color="subtle"/>
  <row align="center" gap={2}>
    <icon name="file-pdf" color="danger" size="2xl"/>
    <box flex="1" gap={0}>
      **PDF edition**
      <text color="secondary" size="xs">Ready for reading and sharing</text>
    </box>
    <button onClick={() => GenUI.openUrl("sandbox:/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf")}>Download PDF</button>
  </row>
  <divider color="subtle"/>
  <row align="center" gap={2}>
    <icon name="file-ms-word" color="info" size="2xl"/>
    <box flex="1" gap={0}>
      **Editable Word edition**
      <text color="secondary" size="xs">For revisions and continued development</text>
    </box>
    <button onClick={() => GenUI.openUrl("sandbox:/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx")}>Download DOCX</button>
  </row>
</box>

[PDF download](sandbox:/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.pdf) · [Editable DOCX download](sandbox:/mnt/data/DPSE_Enterprise_Factory_Architecture_Draft_0.1.docx)

The paper consolidates our work on DPSE, PUFE, PRT and its ontology, specification-driven development, agent skills and harnesses, deterministic workflow execution, enterprise integration, ERP, identity, Forgejo, BI, audit, economic observability, experimentation and capability promotion.

It uses RFC-style normative language (`MUST`, `SHOULD`, `MAY`) and clearly identifies itself as a **proposed experimental architecture specification**, not an official ISO or IETF standard.

Both editions have been rendered and checked; the accessibility audit reports no outstanding findings.
