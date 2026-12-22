# Turn 13

## USER

I want you to write a multi page downloadable resarch paper like, and normative language like ISO or internet RFC like the TCP/IP RFCs or any official technical RFCs

## ASSISTANT

I’ll turn the architecture we’ve developed into a formal, multi-page technical research paper: RFC-style structure, explicit scope, terminology, normative requirements using MUST/SHOULD/MAY, reference architecture, interface and governance requirements, operational semantics, security, observability, experimentation, and a staged conformance roadmap. I’ll include a bibliography of standards and primary project documentation, and provide both an editable document and a PDF.

```unknown
bash -lc cat /home/oai/skills/docx/SKILL.md && printf '\n\n-----PDF SKILL-----\n' && cat /home/oai/skills/pdfs/SKILL.md
```

```unknown
bash -lc sed -n '1,240p' /home/oai/skills/docx/tasks/create_edit.md && printf '\n---TOC---\n' && sed -n '1,220p' /home/oai/skills/docx/tasks/toc_workflow.md && printf '\n---PDF CONVERT---\n' && sed -n '1,200p' /home/oai/skills/pdfs/tasks/convert.md
```

```unknown
bash -lc sed -n '1,240p' /home/oai/skills/docx/tasks/navigation_internal_links.md && printf '\n---VERIFY---\n' && sed -n '1,180p' /home/oai/skills/docx/tasks/verify_render.md
```

```unknown
bash -lc which dot || true; python - <<'PY'
import docx, matplotlib, PIL
print('python-docx', docx.__version__)
print('ok')
PY
```
