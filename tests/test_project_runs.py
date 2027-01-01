"""Project isolation and observable evidence-delivery failures, including actual command execution."""

from __future__ import annotations

import json
import re
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'skills/manuscript-integrity-check/scripts'
sys.path.insert(0, str(SCRIPTS))

import project as projects
import runs

runner = CliRunner()


@pytest.fixture()
def manuscript(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv('MANUSCRIPT_SKILLS_CONFIG', str(tmp_path / 'global'))
    folder = tmp_path / 'paper one'
    folder.mkdir()
    path = folder / 'paper.md'
    path.write_text('# Real test input\n\n## Abstract\n\nLocal analysis.\n')
    return path


def configure(path: Path, *args: str):
    return runner.invoke(projects.app, ['configure', str(path.parent), '--manuscript', path.name,
                                      '--no-code', '--output-dir', 'reviews', *args])


def resolve(path: Path, *args: str):
    return runner.invoke(projects.app, ['resolve', str(path), '--json', *args])


def start(path: Path, skill: str = 'manuscript-prose-edit') -> Path:
    result = runner.invoke(runs.app, ['start', str(path), '--skill', skill])
    assert result.exit_code == 0, (result.output, result.exception)
    return Path(result.output.strip())


def add(run: Path, source: Path, role: str = 'report', skill: str = 'manuscript-prose-edit', *args: str):
    return runner.invoke(runs.app, ['add', str(run), '--skill', skill, '--file', str(source), '--role', role, *args])


def finish(run: Path, skill: str = 'manuscript-prose-edit', status: str = 'completed', *args: str):
    return runner.invoke(runs.app, ['finish', str(run), '--skill', skill, '--status', status, *args])


def write_findings(run: Path, skill: str = 'manuscript-prose-edit') -> Path:
    """The stage's findings.json for the dashboard: nothing found is an empty list, never a missing file."""
    path = run / skill / 'findings.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({'skill': skill, 'findings': [], 'not_checked': []}), encoding='utf-8')
    return path


def test_first_use_asks_missing_context_without_writing(manuscript: Path) -> None:
    result = resolve(manuscript)
    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data['status'] == 'setup_required'
    assert {q['key'] for q in data['questions']} == {'manuscripts', 'code_roots', 'output_dir'}
    output = next(q for q in data['questions'] if q['key'] == 'output_dir')
    assert output['recommended'] == 'reviews' and output['why']
    # The working preferences are asked in the same batch, each with its recommended answer and why.
    assert [(q['key'], q['recommended']) for q in data['preferences']] == [
        ('reports', 'file'), ('edits', 'apply'), ('versions', 'in-place'), ('keep', 'everything')]
    assert all(q['why'] for q in data['preferences'])
    assert not (manuscript.parent / projects.CONFIG).exists()


def test_preferences_never_block_a_run_and_are_saved_only_as_answers(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    saved = yaml.safe_load((manuscript.parent / projects.CONFIG).read_text())
    assert 'settings' not in saved  # the defaults are not answers
    data = json.loads(resolve(manuscript).output)
    assert data['status'] == 'ready' and {q['key'] for q in data['preferences']} == {'reports', 'edits', 'versions', 'keep'}
    start(manuscript)  # a pending preference never holds up the work
    assert configure(manuscript, '--keep', 'results').exit_code == 0
    data = json.loads(resolve(manuscript).output)
    assert data['effective']['keep'] == 'results' and data['sources']['keep'] == 'project'
    assert {q['key'] for q in data['preferences']} == {'reports', 'edits', 'versions'}


def test_a_new_project_copies_the_choices_saved_globally_and_does_not_ask_them(manuscript: Path) -> None:
    global_file = projects.settings.settings_path()
    global_file.parent.mkdir(parents=True)
    global_file.write_text('keep: results\n')
    assert [q['key'] for q in json.loads(resolve(manuscript).output)['preferences']] == ['reports', 'edits', 'versions']
    assert configure(manuscript).exit_code == 0
    assert yaml.safe_load((manuscript.parent / projects.CONFIG).read_text())['settings'] == {'keep': 'results'}


def test_choices_are_shared_by_skills_and_not_asked_again(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    for _ in range(3):
        data = json.loads(resolve(manuscript).output)
        assert data['status'] == 'ready' and not data['questions']
        assert data['effective'] == {'reports': 'file', 'edits': 'apply', 'versions': 'in-place',
                                     'keep': 'everything', 'peer_review': 'auto'}
    for skill in ('manuscript-prose-edit', 'manuscript-deslop', 'manuscript-dashboard', 'manuscript-journal-select'):
        run = start(manuscript, skill)
        assert runs.read(run)['context']['project_file'] == str(manuscript.parent / projects.CONFIG)


def test_conversation_override_is_transient_and_project_outlives_global_change(manuscript: Path) -> None:
    assert configure(manuscript, '--reports', 'file', '--edits', 'conservative').exit_code == 0
    original = (manuscript.parent / projects.CONFIG).read_bytes()
    global_file = projects.settings.settings_path()
    global_file.parent.mkdir(parents=True)
    global_file.write_text('reports: chat\nedits: apply\n')
    data = json.loads(resolve(manuscript, '--reports', 'both', '--edits', 'propose').output)
    assert data['effective']['reports'] == 'both' and data['sources']['reports'] == 'conversation'
    assert data['effective']['edits'] == 'propose'
    assert json.loads(resolve(manuscript).output)['effective']['reports'] == 'file'
    assert (manuscript.parent / projects.CONFIG).read_bytes() == original


def test_missing_location_or_misbound_paper_is_a_targeted_conflict(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    other = manuscript.parent / 'different.md'
    other.write_text('Another manuscript.')
    result = resolve(other)
    assert result.exit_code == 3
    assert json.loads(result.output)['issues'][0]['scope'] == 'manuscript'
    manuscript.unlink()
    data = json.loads(resolve(manuscript).output)
    assert data['status'] == 'conflict' and not data['questions']


def test_unknown_code_is_an_answer_and_related_papers_keep_separate_choices(manuscript: Path) -> None:
    other = manuscript.parent.parent / 'paper-two'
    other.mkdir()
    paper = other / 'paper.md'
    paper.write_text('Other paper')
    assert configure(paper, '--reports', 'both').exit_code == 0
    result = runner.invoke(projects.app, ['configure', str(manuscript.parent), '--manuscript', manuscript.name,
        '--unknown-code', '--output-dir', 'reviews', '--related-manuscript', str(paper)])
    assert result.exit_code == 0, result.output
    data = json.loads(resolve(manuscript).output)
    assert data['project']['code_roots'] is None and not data['questions']
    assert data['effective']['reports'] == 'file'
    assert json.loads(resolve(paper).output)['effective']['reports'] == 'both'


@pytest.mark.parametrize('body', ['schema_version: 99\n', '- broken\n', 'schema_version: 1\nsettings: {edits: anything}\n'])
def test_broken_project_is_preserved(manuscript: Path, body: str) -> None:
    config = manuscript.parent / projects.CONFIG
    config.write_text(body)
    assert resolve(manuscript).exit_code == 2
    assert configure(manuscript).exit_code == 2
    assert config.read_text() == body


def test_configure_preserves_unmentioned_choices_and_future_keys(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    config = manuscript.parent / projects.CONFIG
    data = yaml.safe_load(config.read_text()) | {'future': {'retained': True}}
    config.write_text(yaml.safe_dump(data))
    result = runner.invoke(projects.app, ['configure', str(manuscript.parent), '--peer-review', 'on-request'])
    assert result.exit_code == 0
    data = yaml.safe_load(config.read_text())
    assert data['future'] == {'retained': True} and data['code_roots'] == []
    assert data['settings']['peer_review'] == 'on-request'


def test_invalid_override_never_mutates_settings(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    path = manuscript.parent / projects.CONFIG
    before = path.read_bytes()
    assert resolve(manuscript, '--peer-review', 'invented').exit_code == 2
    assert path.read_bytes() == before


def test_unique_runs_snapshots_reports_and_detectable_tampering(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run, another = start(manuscript), start(manuscript)
    assert run != another and run.parent == manuscript.parent / 'reviews'
    report = manuscript.parent / 'report.md'
    report.write_text('Full findings with actual coverage.')
    assert finish(run).exit_code == 1  # a completed thought is not a saved report
    assert add(run, report).exit_code == 0
    refused = finish(run)  # nor is a report without the findings the dashboard counts
    assert refused.exit_code == 1 and 'no findings.json' in refused.output
    write_findings(run)
    assert finish(run).exit_code == 0
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 0
    (run / 'manuscript-prose-edit/report.md').chmod(0o644)  # a registered file is read-only
    (run / 'manuscript-prose-edit/report.md').write_text('Silently replaced')
    result = runner.invoke(runs.app, ['validate', str(run), '--final'])
    assert result.exit_code == 1 and 'changed evidence' in result.output


def test_source_readme_can_be_retained_without_replacing_the_generated_index(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    source = manuscript.parent / 'README.md'
    source.write_text('The original scientific module documentation.\n')
    index = run / 'manuscript-prose-edit/README.md'
    generated = index.read_text()
    for name in ('README.md', 'evidence/../README.md'):
        rejected = add(run, source, 'input', 'manuscript-prose-edit', '--name', name)
        assert rejected.exit_code == 1
        assert index.read_text() == generated
    retained = add(run, source, 'input', 'manuscript-prose-edit', '--name', 'evidence/module/README.md')
    assert retained.exit_code == 0, (retained.output, retained.exception)
    assert (run / 'manuscript-prose-edit/evidence/module/README.md').read_bytes() == source.read_bytes()
    assert index.read_text().startswith('# manuscript-prose-edit')
    assert 'evidence/module/README.md' in index.read_text()
    assert runner.invoke(runs.app, ['validate', str(run)]).exit_code == 0


def test_real_failed_command_survives_a_successful_rerun(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    args = ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', sys.executable, '-c']
    bad = runner.invoke(runs.app, [*args, "import sys; print('actual failure'); sys.exit(4)"])
    assert bad.exit_code == 4, (bad.output, bad.exception)
    good = runner.invoke(runs.app, [*args, "print('successful retry')"])
    assert good.exit_code == 0, (good.output, good.exception)
    entry = runs.read(run)['skills']['manuscript-prose-edit']
    assert [c['exit_code'] for c in entry['commands']] == [4, 0]
    assert 'actual failure' in (run / entry['commands'][0]['outputs'][0]).read_text()
    assert 'command_failure' in (run / 'manuscript-prose-edit/README.md').read_text()
    assert len(entry['artifacts']) == 4
    # the result is read from exec's own output, never by opening the saved file
    assert 'actual failure' in bad.output and bad.output.strip().splitlines()[-1].startswith('Exit 4')
    many = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--tail', '2', '--',
                                    sys.executable, '-c', "print('\\n'.join(map(str, range(9))))"])
    assert '--- output (last 2 of 9 lines' in many.output and '\n7\n8\n' in many.output and '\n6\n' not in many.output


def test_a_nonexistent_command_is_retained_as_failure(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    result = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', str(run/'absent-program')])
    assert result.exit_code == 127
    assert runs.read(run)['skills']['manuscript-prose-edit']['commands'][0]['exit_code'] == 127


def test_reader_and_referee_completion_requires_real_saved_seat_artifacts(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    report = manuscript.parent / 'report.md'
    report.write_text('Unit-test stand-in; this is not the real-manuscript smoke run.')
    run = start(manuscript, 'manuscript-story')
    assert add(run, report, 'report', 'manuscript-story').exit_code == 0
    assert finish(run, 'manuscript-story').exit_code == 1
    for seat in ('skimmer', 'potential-user', 'informed-outsider'):
        assert add(run, report, 'reader', 'manuscript-story', '--seat', seat, '--name', f'readers/{seat}.md', '--isolation', 'fresh-agent').exit_code == 0
    write_findings(run, 'manuscript-story')
    assert finish(run, 'manuscript-story').exit_code == 0
    second = start(manuscript, 'manuscript-peer-review')
    write_findings(second, 'manuscript-peer-review')
    assert add(second, report, 'report', 'manuscript-peer-review').exit_code == 0
    for seat in ('methods', 'skeptic', 'champion'):
        assert add(second, report, 'referee', 'manuscript-peer-review', '--seat', seat, '--name', f'{seat}.md', '--isolation', 'fresh-agent').exit_code == 0
    assert finish(second, 'manuscript-peer-review').exit_code == 1
    assert add(second, report, 'defence', 'manuscript-peer-review', '--name', 'defence.md', '--isolation', 'fresh-agent').exit_code == 0
    assert add(second, report, 'adjudication', 'manuscript-peer-review', '--name', 'adjudication.md').exit_code == 0
    assert finish(second, 'manuscript-peer-review').exit_code == 0


def test_unshown_change_blocks_handover_and_source_edit_is_detected(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    after = manuscript.parent / 'after.txt'
    after.write_text('Proposed paragraph.')
    assert add(run, after, 'report', 'manuscript-prose-edit', '--name', 'report.md').exit_code == 0
    write_findings(run)
    original = manuscript.read_text()
    manuscript.write_text(original + '\nAdded paragraph.\n')
    assert finish(run).exit_code == 1
    args=['change', str(run), '--skill', 'manuscript-prose-edit', '--section', 'Abstract', '--reason', 'Author-approved clarification', '--after', str(after)]
    assert runner.invoke(runs.app, args).exit_code == 0
    assert finish(run).exit_code == 0
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 1
    assert runner.invoke(runs.app, ['shown', str(run), '--skill', 'manuscript-prose-edit', '--number', '1']).exit_code == 0
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 0


def test_a_run_whose_dashboard_could_not_render_ends_with_its_edits_listed_not_shown(manuscript: Path) -> None:
    """RM19 R3: with the authors away and no dashboard, a run finished blocked with its reason still has an end
    state: the edits nobody saw are listed under that reason, not counted as problems."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    after = manuscript.parent / 'after.txt'
    after.write_text('Proposed paragraph.')
    assert add(run, after, 'report', 'manuscript-prose-edit', '--name', 'report.md').exit_code == 0
    write_findings(run)
    manuscript.write_text(manuscript.read_text() + '\nAdded paragraph.\n')
    assert runner.invoke(runs.app, ['change', str(run), '--skill', 'manuscript-prose-edit', '--section', 'Abstract',
                                    '--reason', 'Clearer.', '--after', str(after)]).exit_code == 0
    assert finish(run).exit_code == 0
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 1  # no reason given yet
    note = manuscript.parent / 'blocked.md'
    note.write_text('The renderer refused the inventory.')
    assert add(run, note, 'report', 'manuscript-dashboard', '--name', 'stage-report.md').exit_code == 0
    blocked = finish(run, 'manuscript-dashboard', 'blocked', '--reason', 'The renderer refused the inventory.')
    assert blocked.exit_code == 0, blocked.output
    result = runner.invoke(runs.app, ['validate', str(run), '--final'])
    assert result.exit_code == 0, result.output
    report = json.loads(result.output)
    assert report['workflow_complete'] is False
    assert report['not_shown']['reason'].startswith('manuscript-dashboard was finished blocked: The renderer')
    assert len(report['not_shown']['changes']) == 1


def test_an_edit_the_authors_were_away_for_passes_when_the_dashboard_shows_it(manuscript: Path) -> None:
    """An unattended run: no edit could be shown in chat, so the rendered dashboard, which shows each recorded edit
    as a diff, is where the authors see it; validate --final lists it instead of failing, and never attests it."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    after = manuscript.parent / 'after.txt'
    after.write_text('Proposed paragraph.')
    assert add(run, after, 'report', 'manuscript-prose-edit', '--name', 'report.md').exit_code == 0
    write_findings(run)
    manuscript.write_text(manuscript.read_text() + '\nAdded paragraph.\n')
    assert runner.invoke(runs.app, ['change', str(run), '--skill', 'manuscript-prose-edit', '--section', 'Abstract',
                                    '--reason', 'Clearer.', '--after', str(after)]).exit_code == 0
    assert finish(run).exit_code == 0
    assert 'nor shown in the rendered dashboard' in runner.invoke(runs.app, ['validate', str(run), '--final']).output
    change = runs.read(run)['skills']['manuscript-prose-edit']['changes'][0]
    rendered = run / 'manuscript-dashboard/dashboard.2'
    rendered.mkdir(parents=True)
    (rendered / 'manuscript-dashboard.html').write_text('<html></html>')
    stale = {'evidence_sha256': {f"../{change['path']}": '0' * 64}}  # rendered before the edit's record changed
    (rendered / 'summary.json').write_text(json.dumps(stale))
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 1
    (rendered / 'summary.json').write_text(json.dumps({'evidence_sha256': {f"../{change['path']}": change['sha256']}}))
    result = runner.invoke(runs.app, ['validate', str(run), '--final'])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)['shown_in_dashboard'] == ['manuscript-prose-edit: Abstract (manuscript-prose-edit/changes/0001.md)']
    assert runs.read(run)['skills']['manuscript-prose-edit']['changes'][0]['shown_in_chat'] is False


def test_partial_is_a_valid_handover_without_claiming_complete(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    report = manuscript.parent / 'report.md'
    report.write_text('Blocked source; no support verdict.')
    assert add(run, report).exit_code == 0
    write_findings(run)
    assert finish(run, status='partial').exit_code == 1
    assert finish(run, 'manuscript-prose-edit', 'partial', '--reason', 'Source inaccessible').exit_code == 0
    result=runner.invoke(runs.app, ['validate', str(run), '--final'])
    assert result.exit_code == 0 and json.loads(result.output)['workflow_complete'] is False


def test_evidence_paths_cannot_escape_or_overwrite_an_attempt(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    report = manuscript.parent / 'report.md'
    report.write_text('Evidence')
    assert add(run, report, 'check', 'manuscript-prose-edit', '--name', '../../escaped.md').exit_code != 0
    assert not (run.parent/'escaped.md').exists()
    assert add(run, report).exit_code == 0
    assert add(run, report).exit_code != 0
    assert (run/'manuscript-prose-edit/report.md').read_text() == 'Evidence'


def test_concurrent_writer_fails_without_touching_manifest(manuscript: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(runs, 'LOCK_WAIT', 1)  # the refusal, without the full minute's wait
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    before = (run/'run.json').read_bytes()
    with runs.FileLock(run/'.writer.lock'):
        result = runner.invoke(runs.app, ['issue', str(run), '--skill', 'manuscript-prose-edit', '--kind', 'test', '--message', 'blocked writer'])
    assert result.exit_code == 3 and 'Run is busy' in result.output
    assert (run/'run.json').read_bytes() == before
    assert runner.invoke(runs.app, ['issue', str(run), '--skill', 'manuscript-prose-edit', '--kind', 'test', '--message', 'retry']).exit_code == 0


def test_interrupted_command_logs_survive_the_next_attempt(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    folder = run/'manuscript-prose-edit/commands'
    folder.mkdir()
    orphan = folder/'0001.stdout.txt'
    orphan.write_text('Interrupted attempt evidence')
    result = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', sys.executable, '-c', "print('retry')"])
    assert result.exit_code == 0, (result.output, result.exception)
    assert orphan.read_text() == 'Interrupted attempt evidence'
    entry = runs.read(run)['skills']['manuscript-prose-edit']
    assert entry['commands'][0]['attempt'] == 2
    assert any(i['kind'] == 'interrupted_attempt' for i in entry['issues'])
    assert any(a['path'].endswith('0001.stdout.txt') for a in entry['artifacts'])


def test_folder_source_is_a_setup_conflict_instead_of_a_startup_crash(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    result = runner.invoke(projects.app, ['configure', str(manuscript.parent), '--manuscript', '.'])
    assert result.exit_code == 0
    result = resolve(manuscript.parent)
    assert result.exit_code == 3 and 'source file inside' in result.output
    result = runner.invoke(runs.app, ['start', str(manuscript.parent), '--skill', 'manuscript-story'])
    assert result.exit_code == 3 and not (manuscript.parent/'reviews').exists()


def test_deleted_source_cannot_silently_pass_final_validation(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    report = manuscript.parent/'report.md'
    report.write_text('Review of source before deletion')
    assert add(run, report).exit_code == 0
    write_findings(run)
    assert finish(run).exit_code == 0
    manuscript.unlink()
    result = runner.invoke(runs.app, ['validate', str(run), '--final'])
    assert result.exit_code == 1 and 'Authoritative source is missing' in result.output


def test_two_seat_quick_pass_retains_findings_without_fabricating_referee_reports(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-peer-review')
    report=manuscript.parent/'report.md'
    report.write_text('Unit-test payload for a quick-pass findings file.')
    assert add(run, report, 'report', 'manuscript-peer-review').exit_code == 0
    for seat in ('desk-editor', 'evidence-statistics'):
        assert add(run, report, 'seat', 'manuscript-peer-review', '--seat', seat, '--name', f'seats/{seat}.md', '--isolation', 'fresh-agent').exit_code == 0
    assert add(run, report, 'defence', 'manuscript-peer-review', '--name', 'defence.md', '--isolation', 'fresh-agent').exit_code == 0
    assert add(run, report, 'adjudication', 'manuscript-peer-review', '--name', 'adjudication.md').exit_code == 0
    write_findings(run, 'manuscript-peer-review')
    assert finish(run, 'manuscript-peer-review').exit_code == 1
    assert finish(run, 'manuscript-peer-review', 'completed', '--review-mode', 'quick').exit_code == 0
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 0


@pytest.mark.skipif(os.name != 'posix', reason='Uses POSIX process-group termination; ordinary command capture is cross-platform.')
def test_killing_a_real_command_preserves_partial_output_and_attempt_metadata(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    command=[sys.executable, str(SCRIPTS/'runs.py'), 'exec', str(run), '--skill', 'manuscript-prose-edit', '--',
             sys.executable, '-c', "import time; print('partial output', flush=True); time.sleep(30)"]
    process=subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    output=run/'manuscript-prose-edit/commands/0001.stdout.txt'
    deadline=time.monotonic()+30  # under a full parallel suite the child takes seconds to start; it is killed once it wrote
    while time.monotonic()<deadline and not (output.exists() and 'partial output' in output.read_text()):
        time.sleep(0.01)
    os.killpg(process.pid, signal.SIGKILL)
    process.communicate(timeout=5)
    assert output.read_text() == 'partial output\n'
    entry=runs.read(run)['skills']['manuscript-prose-edit']
    assert entry['commands'][0]['state'] == 'running' and entry['commands'][0]['exit_code'] is None
    result=runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', sys.executable, '-c', "print('retry')"])
    assert result.exit_code == 0, (result.output, result.exception)
    entry=runs.read(run)['skills']['manuscript-prose-edit']
    assert [(c['attempt'],c['state'],c['exit_code']) for c in entry['commands']] == [(1,'interrupted',None),(2,'finished',0)]
    assert output.read_text() == 'partial output\n'


@pytest.mark.skipif(os.name != 'posix', reason='Uses POSIX process-group termination.')
def test_a_slow_command_never_blocks_another_exec(manuscript: Path, monkeypatch) -> None:
    """The A3 pilot (0.78.0): exec held the run's lock for a 9-minute online scan, and every other recorded command
    gave up after 60 s with "Run is busy". The lock now covers only the two manifest writes."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    monkeypatch.setattr(runs, 'LOCK_WAIT', 2)
    slow = subprocess.Popen([sys.executable, str(SCRIPTS/'runs.py'), 'exec', str(run), '--skill', 'manuscript-prose-edit',
                             '--', sys.executable, '-c', "import time; print('slow', flush=True); time.sleep(30)"],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    try:
        output = run/'manuscript-prose-edit/commands/0001.stdout.txt'
        deadline = time.monotonic()+10
        while time.monotonic() < deadline and not (output.exists() and 'slow' in output.read_text()):
            time.sleep(0.02)
        assert 'slow' in output.read_text()
        result = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', sys.executable, '-c', "print('fast')"])
        assert result.exit_code == 0, (result.output, result.exception)
        commands = runs.read(run)['skills']['manuscript-prose-edit']['commands']
        assert [(c['attempt'], c['state']) for c in commands] == [(1, 'running'), (2, 'finished')]
        assert (run/'manuscript-prose-edit/commands/0002.stdout.txt').read_text() == 'fast\n'
    finally:
        os.killpg(slow.pid, signal.SIGKILL)
        slow.communicate(timeout=5)


def test_exec_runs_where_it_was_called_so_relative_paths_resolve_for_the_caller(tmp_path, monkeypatch) -> None:
    """The 2026-10-22 run: a relative script path resolved against the project folder and failed."""
    import importlib.util, json, sys
    from typer.testing import CliRunner

    scripts = Path(__file__).resolve().parents[1] / "skills/manuscript-integrity-check/scripts"
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location("runs_cwd", scripts / "runs.py")
    runs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runs)
    run = tmp_path / "run"
    run.mkdir()
    (run / "run.json").write_text(json.dumps({"run_id": "R", "started_at": "now", "inputs": [], "skills": {},
                                              "context": {"project_root": str(tmp_path / "elsewhere")}}))
    caller = tmp_path / "caller"
    caller.mkdir()
    (caller / "hello.txt").write_text("here")
    monkeypatch.chdir(caller)
    result = CliRunner().invoke(runs.app, ["exec", str(run), "--skill", "manuscript-story", "--", sys.executable, "-c",
                                           "print(open('hello.txt', encoding='utf-8').read(), end='')"])
    assert result.exit_code == 0, result.output
    command = json.loads((run / "run.json").read_text())["skills"]["manuscript-story"]["commands"][0]
    assert command["cwd"] == caller.resolve().as_posix() and (run / "manuscript-story/commands/0001.stdout.txt").read_text() == "here"


def test_a_renamed_skill_keeps_its_former_name_in_older_runs() -> None:
    assert runs.skill_name('manuscript-dashboard') == 'manuscript-dashboard'
    assert runs.skill_name('manuscript-visualize') == 'manuscript-visualize'  # runs made before 0.10.0
    with pytest.raises(ValueError, match='Unknown manuscript skill'):
        runs.skill_name('manuscript-nonexistent')


def test_every_reader_and_referee_records_whether_it_ran_as_a_fresh_agent(manuscript: Path) -> None:
    """A panel output without --isolation is refused; one read by one agent in turn is kept, recorded as an issue and
    labelled, and a hand-edited manifest that drops the field fails validation."""
    assert configure(manuscript).exit_code == 0
    report = manuscript.parent / 'report.md'
    report.write_text('Unit-test stand-in for a reader report.')
    run = start(manuscript, 'manuscript-story')
    assert add(run, report, 'report', 'manuscript-story').exit_code == 0
    refused = add(run, report, 'reader', 'manuscript-story', '--seat', 'skimmer', '--name', 'readers/skimmer.md')
    assert refused.exit_code == 2 and 'isolation' in refused.output
    assert add(run, report, 'reader', 'manuscript-story', '--seat', 'skimmer', '--name', 'readers/skimmer.md', '--isolation', 'one-agent').exit_code == 0
    for seat in ('potential-user', 'informed-outsider'):
        assert add(run, report, 'reader', 'manuscript-story', '--seat', seat, '--name', f'readers/{seat}.md', '--isolation', 'fresh-agent').exit_code == 0
    entry = runs.read(run)['skills']['manuscript-story']
    assert [i['kind'] for i in entry['issues']] == ['not_independent'] and 'skimmer' in entry['issues'][0]['message']
    write_findings(run, 'manuscript-story')
    assert finish(run, 'manuscript-story').exit_code == 0
    readme = (run / 'manuscript-story/README.md').read_text()
    assert 'seat: skimmer (one agent in turn, not independent)' in readme and 'seat: potential-user (fresh agent)' in readme
    data = runs.read(run)
    del data['skills']['manuscript-story']['artifacts'][1]['isolation']
    runs.save(run, data)
    assert any('does not record whether it ran as a fresh agent' in e for e in runs.problems(run, runs.read(run)))


def test_other_models_are_a_saved_project_choice_and_each_seat_records_its_model(manuscript: Path) -> None:
    """--other-model saves the models the panels also run on (manuscript-other-models), --one-model forgets them, and
    a referee registered with --model shows it in the manifest and the skill's README."""
    assert configure(manuscript, '--other-model', 'codex/gpt-5.6-sol', '--other-model', 'claude').exit_code == 0
    assert json.loads(resolve(manuscript).output)['project']['other_models'] == ['codex/gpt-5.6-sol', 'claude']
    bad = configure(manuscript, '--other-model', 'Codex CLI')
    assert bad.exit_code == 2 and 'CLI/MODEL' in bad.output
    assert configure(manuscript, '--other-model', 'codex', '--one-model').exit_code == 2
    report = manuscript.parent / 'findings.json'
    report.write_text('[]')
    run = start(manuscript, 'manuscript-peer-review')
    assert add(run, report, 'referee', 'manuscript-peer-review', '--seat', 'skeptic@codex', '--isolation', 'fresh-agent',
               '--model', 'codex/gpt-5.6-sol', '--name', 'referees/skeptic@codex.json').exit_code == 0
    [item] = runs.read(run)['skills']['manuscript-peer-review']['artifacts']
    assert item['model'] == 'codex/gpt-5.6-sol' and item['seat'] == 'skeptic@codex'
    assert 'seat: skeptic@codex (fresh agent), on codex/gpt-5.6-sol' in (run / 'manuscript-peer-review/README.md').read_text()
    assert configure(manuscript, '--one-model').exit_code == 0
    assert 'other_models' not in json.loads(resolve(manuscript).output)['project']
    (manuscript.parent / '.manuscript-skills.yaml').write_text('schema_version: 1\nother_models: codex\n')
    assert resolve(manuscript).exit_code == 2


def test_how_an_earlier_panel_output_ran_is_recorded_once_with_its_basis(manuscript: Path, tmp_path: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-peer-review')
    data = runs.read(run)
    seat = tmp_path / 'findings.json'
    seat.write_text('{"findings": []}')
    item = runs.artifact(run, data, 'manuscript-peer-review', seat, 'other', 'seats/a/findings.json')
    item['role'] = 'referee'  # registered before outputs had to say how they ran
    runs.save(run, data)
    basis = ['--basis', 'The manifest notes that isolation followed the skill; each seat folder holds only its brief.']
    path = ['--path', 'manuscript-peer-review/seats/a/findings.json']
    ok = CliRunner().invoke(runs.app, ['isolation', str(run), '--skill', 'manuscript-peer-review', *path, '--isolation', 'fresh-agent', *basis])
    assert ok.exit_code == 0, ok.output
    recorded = runs.read(run)['skills']['manuscript-peer-review']
    assert recorded['artifacts'][-1]['isolation'] == 'fresh-agent' and recorded['artifacts'][-1]['isolation_recorded']['basis'].startswith('The manifest')
    assert any(i['kind'] == 'isolation_recorded_later' for i in recorded['issues'])
    again = CliRunner().invoke(runs.app, ['isolation', str(run), '--skill', 'manuscript-peer-review', *path, '--isolation', 'one-agent', *basis])
    assert again.exit_code != 0 and 'already records' in again.output


def test_a_story_stage_expects_the_readers_saved_for_the_project_and_a_critic_records_how_it_ran() -> None:
    assert runs.expected_readers({'context': {}}) == {'skimmer', 'potential-user', 'informed-outsider'}
    saved = {'context': {'project': {'readers': ['clinician: a hospital physician', 'Bio student: a second-year student']}}}
    assert runs.expected_readers(saved) == {'clinician', 'bio-student'}
    assert 'critic' in runs.PANEL and runs.Role('critic')


def _finished_run(manuscript: Path) -> Path:
    """A completed prose-edit run with a report, a command, a before/after, a dashboard and a stray workspace file."""
    assert configure(manuscript, '--keep', 'results').exit_code == 0
    run = start(manuscript)
    report = manuscript.parent / 'report.md'
    report.write_text('Full findings with actual coverage.')
    assert add(run, report).exit_code == 0
    command = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', sys.executable, '-c', "print('check')"])
    assert command.exit_code == 0, command.output
    assert runner.invoke(runs.app, ['change', str(run), '--skill', 'manuscript-prose-edit', '--section', 'Abstract',
                                    '--reason', 'Clearer.', '--after', str(report), '--shown-in-chat']).exit_code == 0
    (run / 'manuscript-prose-edit/workspace').mkdir()
    (run / 'manuscript-prose-edit/workspace/brief.md').write_text('A seat brief.')
    (run / 'manuscript-dashboard/dashboard').mkdir(parents=True)
    (run / 'manuscript-dashboard/dashboard/manuscript-dashboard.html').write_text('<html></html>')
    write_findings(run)
    assert finish(run).exit_code == 0
    return run


def test_pack_leaves_the_results_and_validates_the_evidence_inside_the_archive(manuscript: Path) -> None:
    run = _finished_run(manuscript)
    result = runner.invoke(runs.app, ['pack', str(run)])
    assert result.exit_code == 0, result.output
    left = sorted(p.relative_to(run).as_posix() for p in run.rglob('*') if p.is_file() and not p.name.startswith('.'))
    assert left == ['README.md', 'evidence.zip', 'manuscript-dashboard/dashboard/manuscript-dashboard.html',
                    'manuscript-prose-edit/README.md', 'manuscript-prose-edit/report.md', 'run.json']
    packed = runs.read(run)['packed']['files']
    assert {'inputs/01-paper.md', 'manuscript-prose-edit/changes/0001.md', 'manuscript-prose-edit/findings.json',
            'manuscript-prose-edit/workspace/brief.md'} <= set(packed)
    assert 'evidence.zip' in (run / 'README.md').read_text()
    assert 'in [evidence.zip](../evidence.zip)' in (run / 'manuscript-prose-edit/README.md').read_text()
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 0
    # A packed run takes no new evidence until it is unpacked.
    refused = add(run, manuscript.parent / 'report.md', 'check', 'manuscript-prose-edit', '--name', 'later.md')
    assert refused.exit_code == 3 and 'unpack' in refused.output
    assert runner.invoke(runs.app, ['unpack', str(run)]).exit_code == 0
    assert not (run / 'evidence.zip').exists() and 'packed' not in runs.read(run)
    assert (run / 'manuscript-prose-edit/workspace/brief.md').read_text() == 'A seat brief.'
    assert runner.invoke(runs.app, ['validate', str(run), '--final']).exit_code == 0
    assert add(run, manuscript.parent / 'report.md', 'check', 'manuscript-prose-edit', '--name', 'later.md').exit_code == 0


def test_pack_refuses_an_unfinished_run_and_a_lost_archive_fails_validation(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    result = runner.invoke(runs.app, ['pack', str(run)])
    assert result.exit_code == 1 and 'still running' in result.output
    assert not (run / 'evidence.zip').exists()
    finished = _finished_run(manuscript)
    assert runner.invoke(runs.app, ['pack', str(finished)]).exit_code == 0
    (finished / 'evidence.zip').unlink()
    result = runner.invoke(runs.app, ['validate', str(finished), '--final'])
    assert result.exit_code == 1 and 'evidence archive' in result.output


def test_handover_puts_the_dashboard_and_word_file_beside_the_manuscript(manuscript: Path) -> None:
    run = _finished_run(manuscript)
    (run / 'manuscript-dashboard/manuscript-review.docx').write_bytes(b'first review')
    result = runner.invoke(runs.app, ['handover', str(run)])
    assert result.exit_code == 0, result.output
    html, docx = manuscript.parent / 'paper.dashboard.html', manuscript.parent / 'paper.review.docx'
    assert html.read_text() == '<html></html>' and docx.read_bytes() == b'first review'
    assert 'paper.dashboard.html' in (run / 'README.md').read_text()
    # The next run replaces the dashboard, but never a Word file the authors may have commented in: its own
    # goes beside it under a dated name, and the command says so without stopping for a question.
    docx.write_bytes(b'first review, with the authors comments')
    second = _finished_run(manuscript)
    (second / 'manuscript-dashboard/dashboard/manuscript-dashboard.html').write_text('<html>second</html>')
    (second / 'manuscript-dashboard/manuscript-review.docx').write_bytes(b'second review')
    result = runner.invoke(runs.app, ['handover', str(second)])
    assert result.exit_code == 0 and '--replace-docx' in result.output and 'kept as it is' in result.output
    assert html.read_text() == '<html>second</html>'
    assert docx.read_bytes() == b'first review, with the authors comments'
    [dated] = manuscript.parent.glob('paper.review.*.docx')
    assert dated.read_bytes() == b'second review'
    assert runner.invoke(runs.app, ['handover', str(second), '--replace-docx']).exit_code == 0
    assert docx.read_bytes() == b'second review'
    # A packed run still hands over: its deliverables stay outside the archive.
    assert runner.invoke(runs.app, ['pack', str(second)]).exit_code == 0
    assert runner.invoke(runs.app, ['handover', str(second)]).exit_code == 0
    assert not list(manuscript.parent.glob('.paper-*'))  # no temporary copy left behind


def test_handover_dry_run_names_the_files_it_would_write_and_writes_none(manuscript: Path) -> None:
    """RM19 R46: the summary names the handed-over files before the handover, and an earlier Word file beside the
    manuscript gives this run's copy a dated name."""
    run = _finished_run(manuscript)
    (run / 'manuscript-dashboard/manuscript-review.docx').write_bytes(b'this run')
    (manuscript.parent / 'paper.review.docx').write_bytes(b'the authors commented here')
    before = sorted(p.name for p in manuscript.parent.iterdir())
    result = runner.invoke(runs.app, ['handover', str(run), '--dry-run'])
    assert result.exit_code == 0, result.output
    planned = [Path(p).name for p in json.loads(result.output)['would_hand_over']]
    assert 'paper.dashboard.html' in planned and 'paper.card.json' in planned
    assert any(n.startswith('paper.review.') and n != 'paper.review.docx' for n in planned)  # the dated copy
    assert sorted(p.name for p in manuscript.parent.iterdir()) == before
    done = runner.invoke(runs.app, ['handover', str(run)])
    assert [Path(p).name for p in json.loads(done.output[:done.output.rindex('}') + 1])['handed_over']] == planned


def test_handover_without_a_dashboard_says_so(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    result = runner.invoke(runs.app, ['handover', str(start(manuscript))])
    assert result.exit_code == 1 and 'render them first' in result.output
    assert not (manuscript.parent / 'paper.dashboard.html').exists()


def test_finishing_a_stage_again_with_the_same_status_keeps_when_it_ended(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    assert finish(run, 'manuscript-prose-edit', 'not_run', '--reason', 'out of scope').exit_code == 0
    first = json.loads((run / 'run.json').read_text(encoding='utf-8'))['skills']['manuscript-prose-edit']['finished_at']
    data = json.loads((run / 'run.json').read_text(encoding='utf-8'))
    data['skills']['manuscript-prose-edit']['finished_at'] = '2020-01-01T00:00:00+00:00'
    (run / 'run.json').write_text(json.dumps(data), encoding='utf-8')
    assert finish(run, 'manuscript-prose-edit', 'not_run', '--reason', 'out of scope').exit_code == 0
    again = json.loads((run / 'run.json').read_text(encoding='utf-8'))['skills']['manuscript-prose-edit']['finished_at']
    assert first and again == '2020-01-01T00:00:00+00:00'


def test_a_registered_file_written_on_afterwards_is_said_at_the_stages_next_command(manuscript: Path) -> None:
    configure(manuscript)
    run = start(manuscript)
    notes = manuscript.parent / "finish-notes.md"
    notes.write_text("First notes.\n", encoding="utf-8")
    assert add(run, notes, 'other').exit_code == 0
    registered = run / 'manuscript-prose-edit' / 'finish-notes.md'
    registered.chmod(0o644)  # a registered file is read-only
    registered.write_text("First notes.\nAppended later.\n", encoding="utf-8")
    other = manuscript.parent / "other.md"
    other.write_text("x\n", encoding="utf-8")
    result = add(run, other, 'other')
    assert result.exit_code == 0 and "finish-notes.md changed after it was registered" in result.output
    assert "finish-notes.2.md" in result.output


def test_a_reused_stage_finishes_with_its_source_and_no_report_of_its_own(manuscript: Path) -> None:
    configure(manuscript)
    run = start(manuscript, 'manuscript-journal-select')
    assert finish(run, 'manuscript-journal-select', 'reused', '--reason',
                  'reused from the run of 24 November').exit_code == 0
    assert finish(run, 'manuscript-journal-select', 'reused').exit_code == 1  # the source is still asked


def test_a_stage_brief_is_written_with_every_mechanical_field_from_the_run(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-improve')
    (manuscript.parent / 'paper-facts.md').write_text('The authors want no new analyses.', encoding='utf-8')
    args = ['brief', str(run), '--skill', 'manuscript-reference-check', '--paper', f"@{manuscript.parent / 'paper-facts.md'}",
            '--stage', 'Check every reference.', '--readable', 'Only the manuscript.']
    result = runner.invoke(runs.app, args)
    assert result.exit_code == 0, result.output
    brief = Path(result.output.strip())
    assert brief == (run / 'manuscript-improve' / 'briefs' / 'reference-check.md').resolve()
    text = brief.read_text(encoding='utf-8')
    assert 'finding and proposal prefix `RF`' in text and '(`RF-C1`)' in text  # never a prefix of the coordinator's
    assert run.resolve().as_posix() in text and '01-paper.md' in text and manuscript.as_posix() in text
    assert 'The authors want no new analyses.' in text and 'Check every reference.' in text
    assert '- `edits`:' in text and not re.search(r"\{[A-Z][A-Z_]*", text)
    # A second brief for the same stage is the next attempt; a skill with no prefix is refused.
    assert Path(runner.invoke(runs.app, args).output.strip()).name == 'reference-check.2.md'
    refused = runner.invoke(runs.app, [*args[:3], 'manuscript-write', *args[4:]])
    assert refused.exit_code != 0
    # The dashboard is a stage of the run that writes no findings: it is briefed, told so.
    made = runner.invoke(runs.app, [*args[:3], 'manuscript-dashboard', *args[4:]])
    assert made.exit_code == 0, made.output
    text = Path(made.output.strip()).read_text(encoding='utf-8')
    assert 'writes no findings.json and no proposals of its own' in text and not re.search(r"\{[A-Z][A-Z_]*", text)


def test_a_file_too_big_for_a_forge_is_kept_out_of_a_commit_of_the_run(manuscript: Path, monkeypatch) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    limit = max(p.stat().st_size for p in run.rglob('*') if p.is_file()) + 1000
    monkeypatch.setattr(runs, 'LARGE_FILE', limit)
    big = run / 'manuscript-reference-check' / 'sources' / 'supplement.zip'
    big.parent.mkdir(parents=True)
    big.write_bytes(b'x' * (limit + 1))
    assert runs.ignore_large(run) == ['/manuscript-reference-check/sources/supplement.zip']
    text = (run / '.gitignore').read_text(encoding='utf-8')
    assert '/manuscript-reference-check/sources/supplement.zip\n' in text and text.startswith('# Written by runs.py')
    monkeypatch.setattr(runs, 'LARGE_FILE', 10 ** 9)
    assert runs.ignore_large(run) == [] and (run / '.gitignore').read_text(encoding='utf-8') == ''


def test_a_panel_stage_is_briefed_one_phase_at_a_time_from_its_plan(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-improve')
    base = ['brief', str(run), '--skill', 'manuscript-peer-review', '--paper', 'Facts.', '--stage', 'Review it.',
            '--readable', 'The manuscript.']
    assert [len(runs.phase_plan(s)) for s in ('manuscript-peer-review', 'manuscript-story', 'manuscript-deslop',
                                              'manuscript-reference-check', 'manuscript-integrity-check')] == [3, 2, 2, 2, 0]
    result = runner.invoke(runs.app, [*base, '--phase', '2'])
    assert result.exit_code == 0, result.output
    brief = Path(result.output.strip())
    assert brief.name == 'peer-review-phase-2.md'
    text = brief.read_text(encoding='utf-8')
    assert '### This phase: 2 of 3' in text and 'workspaces.py defender' in text and 'Return:' in text
    assert runner.invoke(runs.app, [*base, '--phase', '4']).exit_code != 0


def test_a_coordinator_step_handed_to_an_agent_gets_the_template_and_its_part_of_the_skill(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-improve')
    base = ['brief', str(run), '--paper', 'Facts.', '--readable', 'The manuscript.', '--skill', 'manuscript-improve']
    result = runner.invoke(runs.app, [*base, '--step', 'corrected', '--stage', 'Hold JA-C3.'])
    assert result.exit_code == 0, result.output
    brief = Path(result.output.strip())
    assert brief.name == 'corrected.md'
    text = brief.read_text(encoding='utf-8')
    # the template's rules travel with it, the uv rule among them, and the step's part is the skill's own text
    assert '12. **Python of your own**' in text and 'steps 5 and 6 of "Build the corrected version"' in text
    assert 'Hold JA-C3.' in text and 'finding and proposal prefix `IM`' in text
    assert runner.invoke(runs.app, [*base, '--step', 'revise']).exit_code == 0  # --stage may be left out
    for bad in (['--step', 'polish'], ['--step', 'recheck', '--phase', '1']):
        assert runner.invoke(runs.app, [*base, *bad]).exit_code != 0


def test_times_says_where_a_runs_time_went_by_stage_and_by_step(manuscript: Path) -> None:
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    for _ in range(2):
        done = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-prose-edit', '--', sys.executable,
                                        '-c', 'pass'])
        assert done.exit_code == 0, done.output
    result = runner.invoke(runs.app, ['times', str(run), '--json'])
    assert result.exit_code == 0, result.output
    got = json.loads(result.output)
    assert got['stages'][0]['stage'] == 'manuscript-prose-edit'
    assert got['steps'][0]['runs'] == 2 and got['steps'][0]['failed'] == 0
    assert 'over 2 run(s)' in runner.invoke(runs.app, ['times', str(run)]).output
    assert runs._what_ran(['uv', 'run', '--script', 'scripts/revise.py', 'a.md']) == 'revise.py'
    assert runs._what_ran(['uv', 'run', '--script', '../x/collect.py', 'letters', 'R']) == 'collect.py letters'
    # A seat models.py ran is timed by its own record, outside exec: the panel's cost shows too.
    seat = run / 'manuscript-peer-review' / 'seats' / 'skeptic'
    seat.mkdir(parents=True)
    (seat / 'seat-run.json').write_text(json.dumps({'seconds': 150.0, 'status': 'answered', 'model': 'm'}),
                                        encoding='utf-8')
    got = json.loads(runner.invoke(runs.app, ['times', str(run), '--json']).output)
    assert got['seats'] == [{'seat': 'manuscript-peer-review/seats/skeptic', 'seconds': 150.0, 'status': 'answered',
                             'model': 'm'}]
    assert 'manuscript-peer-review/seats/skeptic: 2.5 min' in runner.invoke(runs.app, ['times', str(run)]).output


def test_words_gives_every_length_with_its_rule(tmp_path: Path) -> None:
    """One counter for every stage: the file, the running text and the editor's counts, each naming its rule."""
    paper = tmp_path / "paper.md"
    paper.write_text("# A title here\n\n## Abstract\n\nFive words in the abstract.\n\n## Introduction\n\n"
                     "Some [linked](https://example.org/a) words in the body.\n\n**Figure 1.** A caption.\n\n"
                     "## References\n\n1. Doe J. A paper. 2020.\n", encoding="utf-8")
    result = runner.invoke(runs.app, ['words', str(paper), '--json'])
    assert result.exit_code == 0, result.output
    got = {r['count']: r for r in json.loads(result.output)['counts']}
    assert set(got) == {'file', 'running_text', 'body', 'abstract', 'captions', 'tables'}
    assert got['file']['words'] == len(paper.read_text().split())
    assert got['abstract']['words'] == 5 and got['body']['words'] == 6
    assert got['running_text']['words'] < got['file']['words'] and all(r['rule'] for r in got.values())
    shown = runner.invoke(runs.app, ['words', str(paper)]).output
    assert shown.startswith('Lengths of paper.md, by rule:') and 'wc -w' in shown


def test_handover_writes_the_manuscripts_card_beside_it(manuscript: Path) -> None:
    """A page that lists every project's manuscript reads one small file beside each: the draft, its latest Google
    Doc, the run, and the open findings, so no run folder needs to be committed."""
    import yaml

    run = _finished_run(manuscript)
    settings = manuscript.parent / '.manuscript-skills.yaml'
    data = yaml.safe_load(settings.read_text())
    data['coauthors'] = {'drive': 'connector', 'folder_id': 'FOLDER', 'round_folder': 'v{round}',
                         'rounds': {'v0.9': {'docs': {'paper.md': 'https://docs.google.com/document/d/OLD/edit'}},
                                    'v0.10': {'docs': {'paper.md': 'https://docs.google.com/document/d/NEW/edit'}}}}
    settings.write_text(yaml.safe_dump(data))
    finding = {'category': 'Claims', 'section': 'Abstract', 'summary': 'A claim without support.', 'severity': 'major',
               'assessment': 'confirmed', 'resolution': 'open', 'decision': True}
    (run / 'manuscript-dashboard/findings.json').write_text(json.dumps({
        'schema_version': 2, 'title': 'Paper One', 'run_id': 'R1',
        'findings': [finding | {'id': 'P1'}, finding | {'id': 'P2', 'assessment': 'dismissed'},
                     finding | {'id': 'P3', 'severity': 'minor', 'decision': False, 'resolution': 'addressed'}],
        'decisions': [{'id': 'D1'}, {'id': 'D2'}],
        'todo': {'marks': [{'run_id': 'R1', 'id': 'D2', 'mark': 'approved'}, {'run_id': 'R0', 'id': 'D1', 'mark': 'approved'}]}}))
    result = runner.invoke(runs.app, ['handover', str(run)])
    assert result.exit_code == 0, result.output
    got = json.loads((manuscript.parent / 'paper.card.json').read_text())
    assert got['schema_version'] == 1 and got['manuscript'] == 'paper.md' and got['title'] == 'Paper One'
    assert got['google_doc'] == {'round': 'v0.10', 'url': 'https://docs.google.com/document/d/NEW/edit'}
    assert got['run'] == run.relative_to(manuscript.parent).as_posix() and got['dashboard'] == 'paper.dashboard.html'
    assert got['counts'] == {'open': 1, 'open_rule': 'confirmed or candidate problems left open; no re-check ran',
                             'by_severity': {'major': 1}, 'by_category': {'Claims': 1}, 'decisions_open': 2}
    assert got['findings'] == [{'id': 'P1', 'category': 'Claims', 'section': 'Abstract', 'severity': 'major',
                                'summary': 'A claim without support.', 'decision': True}]
    assert str(manuscript.parent / 'paper.card.json') in result.output


def test_the_card_counts_after_the_recheck_and_takes_the_manuscripts_title(manuscript: Path) -> None:
    """RM19 R45: the card and the dashboard of one run gave two open counts, and the card carried collect's default
    title."""
    run = _finished_run(manuscript)
    finding = {'category': 'Claims', 'section': 'Abstract', 'summary': 'A claim.', 'severity': 'major',
               'assessment': 'confirmed', 'resolution': 'open'}
    (run / 'manuscript-dashboard/findings.json').write_text(json.dumps({
        'schema_version': 2, 'title': 'What the manuscript review found', 'run_id': 'R1',
        'manuscript': {'title': 'Foo and tumour growth'},
        'findings': [finding | {'id': 'P1'}, finding | {'id': 'P2', 'sources': [{'skill': 'x', 'id': 'P9'}]},
                     finding | {'id': 'P3'}]}))
    (run / 'manuscript-improve').mkdir(exist_ok=True)
    (run / 'manuscript-improve/recheck.json').write_text(json.dumps({'concerns': [
        {'id': 'P1', 'verdict': 'fully'}, {'id': 'P9', 'verdict': 'fully'}, {'id': 'P3', 'verdict': 'partly'}]}))
    assert runner.invoke(runs.app, ['handover', str(run)]).exit_code == 0
    got = json.loads((manuscript.parent / 'paper.card.json').read_text())
    assert got['title'] == 'Foo and tumour growth'
    assert got['counts']['open'] == 1 and 'recheck.json' in got['counts']['open_rule']  # P2 merged P9, found fixed
    assert [f['id'] for f in got['findings']] == ['P3']


def test_the_dashboard_stage_s_rendered_page_is_its_report(manuscript: Path, tmp_path: Path) -> None:
    """The dashboard writes no stage report of its own: its rendered page stands for one, so finishing it needs no
    stand-in report."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-improve')
    page = tmp_path / 'paper.dashboard.html'
    page.write_text('<html>the run</html>', encoding='utf-8')
    assert add(run, page, 'other', 'manuscript-dashboard', '--name', 'paper.dashboard.html').exit_code == 0
    runner.invoke(runs.app, ['finish', str(run), '--skill', 'manuscript-dashboard', '--status', 'completed'])
    assert not any('manuscript-dashboard: no saved report' in p for p in runs.problems(run, runs.read(run)))


def test_a_check_that_exits_1_to_list_what_it_found_is_recorded_as_listed_not_failed(manuscript: Path, tmp_path: Path) -> None:
    """RM19 R40: number_check.py's exit 1 means it listed candidates; times and the retrospective counted it failed."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    check = tmp_path / 'number_check.py'
    check.write_text('import sys\nprint("2 candidates")\nsys.exit(1)\n')
    other = tmp_path / 'mine.py'
    other.write_text('import sys\nsys.exit(1)\n')
    for script, extra in ((check, []), (other, []), (other, ['--listed', '1'])):
        result = runner.invoke(runs.app, ['exec', str(run), '--skill', 'manuscript-integrity-check', *extra, '--',
                                          sys.executable, str(script)])
        assert result.exit_code == 1
    commands = runs.read(run)['skills']['manuscript-integrity-check']['commands']
    assert [bool(c.get('listed')) for c in commands] == [True, False, True]
    issues = runs.read(run)['skills']['manuscript-integrity-check']['issues']
    assert sum(i['kind'] == 'command_failure' for i in issues) == 1


def test_a_recorded_change_s_reason_is_amended_and_the_first_wording_kept(manuscript: Path) -> None:
    """RM19 R14: three change records carried a reader count off by one, and nothing could correct them."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    after = manuscript.parent / 'after.txt'
    after.write_text('Proposed paragraph.')
    assert runner.invoke(runs.app, ['change', str(run), '--skill', 'manuscript-story', '--section', 'Abstract',
                                    '--reason', 'Three readers stopped here.', '--after', str(after)]).exit_code == 0
    assert runner.invoke(runs.app, ['amend', str(run), '--skill', 'manuscript-story', '--number', '1',
                                    '--reason', 'Two readers stopped here.']).exit_code != 0  # no --why
    result = runner.invoke(runs.app, ['amend', str(run), '--skill', 'manuscript-story', '--number', '1',
                                      '--reason', 'Two readers stopped here.', '--why', 'The count was off by one.'])
    assert result.exit_code == 0, result.output
    record = runs.read(run)['skills']['manuscript-story']['changes'][0]
    assert record['amended'][0]['reason'] == 'Two readers stopped here.' and record['amended'][0]['why']
    assert 'Reason: Three readers stopped here.' in (run / record['path']).read_text()  # the file keeps the first
    assert not any('manuscript-story' in p and 'amended' in p for p in runs.problems(run, runs.read(run)))


def test_an_edit_may_name_its_passage_by_line(manuscript: Path) -> None:
    """RM19 R21 (rest): a passage copied by hand into a long edit list missed by a character; its line number cannot."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript)
    edits = manuscript.parent / 'edits.json'
    edits.write_text(json.dumps([{'lines': '5', 'after': 'Analysis on the local machine.', 'reason': 'Clearer.'}]))
    result = runner.invoke(runs.app, ['apply', str(run), '--skill', 'manuscript-prose-edit', '--edits', str(edits),
                                      '--by', 'claude'])
    assert result.exit_code == 0, (result.output, result.exception)
    assert 'Analysis on the local machine.' in manuscript.read_text()
    edits.write_text(json.dumps([{'lines': '40-41', 'after': 'x', 'reason': 'r'}]))
    refused = runner.invoke(runs.app, ['apply', str(run), '--skill', 'manuscript-prose-edit', '--edits', str(edits),
                                       '--by', 'claude'])
    assert refused.exit_code != 0 and 'not a line or range' in ' '.join(refused.output.split())


def test_a_file_a_stage_writes_outside_the_run_is_recorded_with_its_digest(manuscript: Path, tmp_path: Path) -> None:
    """RM19 R12 (rest): venue facts a stage saved to the user's catalogue left no trace in the run, and the next
    run could not tell where the reading went."""
    assert configure(manuscript).exit_code == 0
    run = start(manuscript, 'manuscript-journal-select')
    catalogue = tmp_path / 'global' / 'venues.yaml'
    catalogue.parent.mkdir(parents=True, exist_ok=True)
    catalogue.write_text('venues: {}\n', encoding='utf-8')
    result = runner.invoke(runs.app, ['wrote', str(run), '--skill', 'manuscript-journal-select', '--file',
                                      str(catalogue), '--why', 'venue facts read in this run'])
    assert result.exit_code == 0, (result.output, result.exception)
    (item,) = runs.read(run)['skills']['manuscript-journal-select']['written_outside']
    assert item['path'] == catalogue.resolve().as_posix() and len(item['sha256']) == 64
    assert 'Written outside the run' in (run / 'manuscript-journal-select' / 'README.md').read_text(encoding='utf-8')
    inside = run / 'note.txt'
    inside.write_text('x', encoding='utf-8')
    refused = runner.invoke(runs.app, ['wrote', str(run), '--skill', 'manuscript-journal-select', '--file',
                                       str(inside), '--why', 'w'])
    assert refused.exit_code != 0 and 'inside the run folder' in ' '.join(refused.output.replace('│', ' ').split())
