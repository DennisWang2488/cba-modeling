"""Repository cleanup of 24 Sept 2026: keep the working set, move everything else into _archive/ (nothing is deleted
except the English study guide, which the user asked to remove and which is recoverable from git history).
Tracked files move with `git mv` so their history follows them. Writes _archive/MANIFEST_2026-09-24.md.
Run from the repository root: python dataset/cleaning_work/cleanup_20260924.py
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
tracked = set(subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines())

MOVES = []  # (source, destination, reason)
def add(src, dst_dir, reason, new_name=None):
    MOVES.append((src, f'{dst_dir}/{new_name or Path(src).name}', reason))

ADV = '_archive/advisor_2026-09'
for f in ['CBA_clause_data_2026-09-23.xlsx', 'CBA_clause_data_v1.1.xlsx', 'CBA_research_log_2026-09-22.md',
          'CBA_status_page_2026-09-22.html', 'stylized_model_v1.md']:
    add(f'attachments/{f}', f'{ADV}/attachments', 'advisor attachment (working copy as of 24 Sept)')
for f in ['advisor_attachments_20260922.zip', 'attachments_20260924.zip', 'email_to_advisor_2026-09-16.md',
          'email_to_advisor_2026-09-24.md', 'correction_to_advisor_2026-09-24_DRAFT.md']:
    add(f'correspondence/{f}', f'{ADV}/correspondence', 'advisor correspondence')
add('email_to_advisor_2026-09-24.md', f'{ADV}/correspondence', 'latest draft of the 24 Sept email (02:24), Q6 corrected', 'email_to_advisor_2026-09-24_final_draft.md')
add('attachments_20260924.zip', f'{ADV}/correspondence', 'latest 24 Sept bundle (02:27)', 'attachments_20260924_final.zip')
add('meeting_note_2026-09-17.html', f'{ADV}/attachments', 'source of the status page', 'status_page_source.html')
for f in ['spot_check_30.xlsx', 'spot_check_control_30.xlsx']:
    add(f'attachments/{f}', 'dataset/review', 'working human-review sheet (kept)')

OLD = '_archive/superseded_dataset'
for f in ['_table.html', 'excluded.txt', 'clauses_v0.csv', 'clauses_v1.csv', 'codebook_v1.json', 'codebook_v1.1.json', 'codebook_v1.2.json',
          'projects_registry_v0.csv', 'update_docs.py', 'update_docs2.py', 'update_docs3.py', 'build_registry.py', 'integrate_port_washington.py']:
    add(f'dataset/{f}', OLD, 'superseded version or one-off script already applied')

AUD = '_archive/cleaning_audit'
for f in ['ac_audit.py', 'ac_candidates.tsv', 'ac_proposals.py', 'ac_report.json', 'after_Clauses.png', 'after_Codebook_fields.png',
          'after_README.png', 'after_Summary.png', 'before_README.png', 'before_Summary.png', 'b_build.py', 'b_report.md',
          'd_audit.py', 'd_audit_output.txt', 'd_propose.py', 'd_resolved.tsv', 'inventory.py', 'preview_workbook.mjs',
          'qa_ac_final.py', 'qa_analysis.py', 'rebuild.log', 'workbook_build.log', 'write_cleaning_report.py', 'obligor_map.csv']:
    add(f'dataset/cleaning_work/{f}', AUD, 'v1.1 cleaning audit helper or output; not needed to rebuild')
snap = ROOT / 'dataset/cleaning_work/snapshots'
for p in sorted(snap.iterdir()):
    if p.name not in ('clauses_v1.1_before_20260923.csv', 'clauses_v1.1_before_20260924.csv'):
        add(f'dataset/cleaning_work/snapshots/{p.name}', '_archive/snapshots', 'pre-change snapshot not read by any rebuild script')

for f in ['DDID_regulator_repositioning.md', 'continuation_prompt_2026-09-16.md', 'meeting_note_2026-09-17.md',
          'meeting_note_2026-09-17_original.html', 'research_direction_evaluation_2026-09-09.md']:
    add(f'notes/{f}', '_archive/notes', 'earlier note')
add('early_exploration', '_archive', 'work of 5-16 Sept (Lancaster noise, clean-energy menu, toy model)')
for f in ['build.log', 'stylized_model_v1.aux', 'stylized_model_v1.log', 'stylized_model_v1.out']:
    add(f'model/{f}', '_archive/model_build', 'LaTeX build byproduct (regenerable)')

def run(*a):
    subprocess.run(a, cwd=ROOT, check=True)

done = []
for src, dst, why in MOVES:
    s, d = ROOT / src, ROOT / dst
    if not s.exists():
        continue
    d.parent.mkdir(parents=True, exist_ok=True)
    is_tracked = src in tracked or any(t.startswith(src + '/') for t in tracked)
    if is_tracked:
        run('git', 'mv', src, dst)
    else:
        s.rename(d)
    done.append((src, dst, why, 'git mv' if is_tracked else 'mv'))

guide_en = 'notes/dataset_guide_2026-09-23.html'
if (ROOT / guide_en).exists():
    run('git', 'rm', '-q', '-f', guide_en)
    done.append((guide_en, '(removed; recoverable from git history)', 'English study guide, removed at user request', 'git rm'))

for d in ['attachments', 'correspondence']:
    p = ROOT / d
    if p.exists() and not any(p.iterdir()):
        p.rmdir()

lines = ['# Archive manifest, 24 September 2026', '',
         'Moved by `dataset/cleaning_work/cleanup_20260924.py`. Nothing was deleted except the English study guide (recoverable from git).', '',
         '| From | To | Why | How |', '|---|---|---|---|']
lines += [f'| `{a}` | `{b}` | {c} | {e} |' for a, b, c, e in done]
man = ROOT / '_archive' / 'MANIFEST_2026-09-24.md'
man.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(len(done), 'moves; manifest', man)
