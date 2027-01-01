// The run's view, computed from what run.json and the stages' own files say. Pure: no `$`, no I/O.

import type {
  ManuscriptAnswer,
  ManuscriptDecision,
  ManuscriptOptionText,
  ManuscriptOutput,
  ManuscriptPhase,
  ManuscriptPhaseId,
  ManuscriptReferees,
  ManuscriptRunView,
  ManuscriptSetting,
  ManuscriptStage,
  ManuscriptStageState,
  ManuscriptTodoMark,
} from '../../types'

// The parts of run.json (written by runs.py) the view reads.
export type RunRecord = { recorded_at?: string; finished_at?: string }
export type RunArtifact = RunRecord & { path: string; role: string; seat?: string | null; sha256?: string }
export type RunChange = RunRecord & { section: string; path: string }
export type RunSkill = {
  status: string
  reason?: string
  artifacts: RunArtifact[]
  issues: (RunRecord & { kind: string; message: string })[]
  changes: RunChange[]
  commands: RunRecord[]
  // progress records, kept by runs.py; absent in older runs
  started_at?: string
  finished_at?: string
  // the stage's newest findings.json, counted by `finish`
  counts?: { findings: number; proposals: number; decisions: number }
  // the coordinator's own stages (`runs.py stage`), under manuscript-improve
  stages?: Record<string, RunStep>
}
export type RunStep = { status: string | null; started_at?: string | null; finished_at?: string | null; reason?: string }
export type RunJson = {
  run_id: string
  started_at: string
  context?: {
    effective?: Record<string, string>
    sources?: Record<string, string>
    project_root?: string
    project?: { readers?: string[]; other_models?: string[] }
  }
  // `remote`: a connected document's location; `original` is then its local reading copy
  inputs?: { original: string; snapshot: string; remote?: string | null }[]
  skills: Record<string, RunSkill>
  versions?: { new: string }[]
  handover?: { path: string }[]
  // the run stops for the authors (`runs.py wait`), cleared by `resume`
  waiting?: { since?: string; questions?: string[] } | null
  // the stages the run means to run (`start --plan`): skills and the coordinator's own stages
  plan?: string[]
}

// What a stage's newest findings*.json holds, in counts and the decisions only the authors can make.
export type FindingsSummary = {
  findings: number
  proposals: number
  decisions: {
    id: string
    summary: string
    section?: string
    detail?: string
    action?: string
    quote?: string
    // the alternatives the decision or a finding behind it lists (`options` in findings.json), when it lists them
    options?: string[]
    optionTexts?: ManuscriptOptionText[]
    findingIds: string[]
    // the stages' own ids of the findings behind it
    stageIds?: string[]
  }[]
}

// STEM.todo.json as the dashboard's To-do tab saves it (dashboard.py `MarksFile`): every mark of every run.
export type MarksFile = { schema_version: 1; manuscript: string; marks: ManuscriptTodoMark[] }

// The deliverables the assembly writes, found in the run folder (absolute paths).
export type AssemblyFiles = {
  dashboard: string | null
  word: string | null
  workbook: string | null
  corrected: string | null
  recheck: string | null
  // the newest revision.json's questions for the authors
  questions: { id: string; question: string }[]
}

export type Gathered = {
  runPath: string
  data: RunJson
  findings: Record<string, FindingsSummary>
  files: AssemblyFiles
  referees: ManuscriptReferees | null
  // the manuscript's title, read from the run's snapshot
  title?: string | null
  // the marks in STEM.todo.json
  marks?: ManuscriptTodoMark[]
  now: number
}

const REVIEW: [string, string][] = [
  ['manuscript-integrity-check', 'Integrity check'],
  ['manuscript-reference-check', 'References'],
  ['manuscript-reporting-check', 'Reporting'],
  ['manuscript-figures', 'Figures and tables'],
  ['manuscript-policy-fit', 'Policy fit'],
  ['manuscript-journal-select', 'Journal selection'],
  ['manuscript-peer-review', 'Peer review'],
]
// revise is the coordinator's own stage, recorded under manuscript-improve
const EDITING: [string, string][] = [
  ['revise', 'Revise'],
  ['manuscript-prose-edit', 'Prose edit'],
  ['manuscript-deslop', 'Deslop'],
  ['manuscript-story', 'Story'],
  ['manuscript-journal-adapt', 'Journal adaptation'],
]
const ASSEMBLY: [string, string][] = [
  ['manuscript-dashboard', 'Dashboard'],
  ['corrected', 'Corrected version'],
  ['recheck', 'Re-check'],
  ['word', 'Word review'],
  ['workbook', 'Changes workbook'],
  ['handover', 'Handover'],
]
const COORDINATOR = 'manuscript-improve'
const DASHBOARD = 'manuscript-dashboard'
// revise/stage-report.md; revise/report.md in older runs (and their numbered attempts)
const REVISE_REPORT = /\/revise[^/]*\/(?:stage-)?report[^/]*\.md$/
const STATUS: Record<string, ManuscriptStageState> = {
  completed: 'done',
  reused: 'reused',
  partial: 'partial',
  blocked: 'blocked',
  not_run: 'skipped',
  running: 'running',
}
export const FINISHED: readonly ManuscriptStageState[] = ['done', 'reused', 'partial', 'blocked', 'skipped']

const MEANINGS: Record<string, Record<string, string>> = {
  edits: {
    apply: 'applies every change that needs no decision of yours; listed in the changes workbook',
    conservative: 'applies routine and evidence-backed corrections; proposes the rest',
    propose: 'applies nothing; every change is a proposal you approve',
    none: 'report only; no file of yours changes',
  },
  versions: {
    'in-place': 'edits go into the manuscript file; the earlier version is in git or a backup beside it',
    immutable: 'edits go into a new version file; no earlier file changes',
  },
  reports: {
    file: 'reports saved in the run; headlines in the chat',
    chat: 'reports shown in full in the chat',
    both: 'reports saved in the run and shown in full in the chat',
  },
  keep: {
    everything: 'every intermediate file stays in the run folder',
    results: 'the evidence is packed into evidence.zip at the end',
  },
  peer_review: {
    auto: 'simulated referees run in the full workflow',
    'on-request': 'referees run only when asked',
    off: 'no simulated referees',
  },
}

export function time(stamp: string | undefined | null): number | null {
  if (!stamp) return null
  const ms = Date.parse(stamp)
  return Number.isNaN(ms) ? null : ms
}

function records(skill: RunSkill): number[] {
  const all: (string | undefined)[] = []
  for (const list of [skill.artifacts, skill.issues, skill.changes, skill.commands]) {
    for (const one of list ?? []) all.push(one.recorded_at, one.finished_at)
  }
  return all.map(time).filter((ms): ms is number => ms !== null)
}

// Without a start record, a stage is taken to start at `since` (the run's start for the review stages, which
// start together; the stage before it for an editing stage) or at its first record, whichever is earlier.
function elapsed(
  skill: RunSkill,
  state: ManuscriptStageState,
  now: number,
  since: number | null,
): Pick<ManuscriptStage, 'elapsedMs' | 'isElapsedApprox'> {
  const start = time(skill.started_at)
  const times = records(skill)
  if (start !== null) {
    const finished = time(skill.finished_at)
    const end = state === 'running' ? now : (finished ?? (times.length ? Math.max(...times) : null))
    return { elapsedMs: end === null ? null : end - start, isElapsedApprox: state !== 'running' && finished === null }
  }
  if (times.length === 0) return { elapsedMs: since !== null && state === 'running' ? now - since : null, isElapsedApprox: true }
  const end = state === 'running' ? now : Math.max(...times)
  return { elapsedMs: end - Math.min(...times, since ?? Infinity), isElapsedApprox: true }
}

// Where a stage left off, and the next editing stage is taken to start: revise at its report, a skill at its
// last record.
function endOf(data: RunJson, id: string): number | null {
  if (id === 'revise') {
    const coordinator = data.skills[COORDINATOR]
    return (
      time(coordinator?.stages?.revise?.finished_at) ??
      time(coordinator?.artifacts.filter(item => REVISE_REPORT.test(item.path)).at(-1)?.recorded_at)
    )
  }
  const skill = data.skills[id]
  const times = skill ? records(skill) : []
  return time(skill?.finished_at) ?? (times.length ? Math.max(...times) : null)
}

// One of the coordinator's own stages as `runs.py stage` recorded it: its state and exact times.
function fromStep(g: Gathered, stage: ManuscriptStage, step: RunStep): ManuscriptStage {
  const state = step.status ? (STATUS[step.status] ?? 'running') : 'pending'
  const start = time(step.started_at)
  const end = state === 'running' ? g.now : time(step.finished_at)

  return {
    ...stage,
    state,
    status: step.status,
    elapsedMs: start === null || end === null ? null : end - start,
    isElapsedApprox: false,
    reason: step.reason?.trim() || null,
  }
}

// The newest report a stage registered: stage-report.md (report.md in older runs), then numbered later attempts.
function newestReport(runPath: string, skill: RunSkill): string | null {
  const reports = skill.artifacts.filter(item => item.role === 'report')
  const last = reports.at(-1)
  return last ? `${runPath}/${last.path}` : null
}

function blank(id: string, label: string, phase: ManuscriptPhaseId): ManuscriptStage {
  return {
    id,
    label,
    phase,
    state: 'pending',
    status: null,
    elapsedMs: null,
    isElapsedApprox: false,
    findings: null,
    proposals: null,
    held: null,
    edits: null,
    report: null,
    reason: null,
  }
}

function fromSkill(
  g: Gathered,
  id: string,
  label: string,
  phase: ManuscriptPhaseId,
  since: number | null = null,
): ManuscriptStage {
  const skill = g.data.skills[id]
  const stage = blank(id, label, phase)
  if (!skill) return stage
  const state = STATUS[skill.status] ?? 'running'
  const found = g.findings[id]
  // the findings file when it was read; else what `finish` counted (a packed run keeps no findings file)
  const counted = found ? { ...found, decisions: found.decisions.length } : skill.counts

  return {
    ...stage,
    state,
    status: skill.status,
    ...elapsed(skill, state, g.now, since),
    findings: counted?.findings ?? null,
    proposals: counted?.proposals ?? null,
    held: counted?.decisions ?? null,
    edits: skill.changes.length > 0 ? skill.changes.length : null,
    report: newestReport(g.runPath, skill),
    reason: skill.reason?.trim() || null,
  }
}

function revise(g: Gathered, edits: string | undefined): ManuscriptStage {
  const stage = blank('revise', 'Revise', 'editing')
  const coordinator = g.data.skills[COORDINATOR]
  if (!coordinator) return stage
  const report = coordinator.artifacts.filter(item => REVISE_REPORT.test(item.path)).at(-1)
  const step = coordinator.stages?.revise
  if (step) {
    const recorded = fromStep(g, stage, step)
    const end = recorded.state === 'running' ? null : time(step.finished_at)
    const changes = coordinator.changes.filter(change => end === null || (time(change.recorded_at) ?? 0) <= end)
    return { ...recorded, edits: changes.length, report: report ? `${g.runPath}/${report.path}` : null }
  }
  if (edits === 'none') return { ...stage, state: 'skipped', reason: 'Report only: nothing is applied.' }
  const brief = coordinator.artifacts.find(item => /(^|\/)stage-brief-revise/.test(item.path))
  const start = time(brief?.recorded_at) ?? time(coordinator.changes[0]?.recorded_at)
  const end = time(report?.recorded_at)
  const changes = coordinator.changes.filter(change => end === null || (time(change.recorded_at) ?? 0) <= end)
  if (!report && !brief && changes.length === 0) return stage

  return {
    ...stage,
    state: report ? 'done' : 'running',
    status: report ? 'completed' : 'running',
    elapsedMs: start === null ? null : (end ?? g.now) - start,
    isElapsedApprox: true,
    edits: changes.length,
    report: report ? `${g.runPath}/${report.path}` : null,
  }
}

function assembly(g: Gathered, id: string, label: string): ManuscriptStage {
  if (id === 'manuscript-dashboard') {
    const stage = fromSkill(g, id, label, 'assembly')
    if (g.files.dashboard && stage.state === 'pending') return { ...stage, state: 'done' }
    if (g.files.dashboard && stage.state === 'running') return { ...stage, state: 'done', status: 'rendered' }
    return stage
  }
  const stage = blank(id, label, 'assembly')
  const file =
    id === 'corrected'
      ? g.files.corrected
      : id === 'recheck'
        ? g.files.recheck
        : id === 'word'
          ? g.files.word
          : id === 'workbook'
            ? g.files.workbook
            : (g.data.handover?.at(-1)?.path ?? null)
  const step = g.data.skills[COORDINATOR]?.stages?.[id]
  if (step) return { ...fromStep(g, stage, step), report: id === 'handover' ? null : file }
  if (id === 'corrected' && g.data.context?.effective?.edits === 'none') {
    return { ...stage, state: 'skipped', reason: 'Report only: no corrected version.' }
  }

  return file ? { ...stage, state: 'done', report: id === 'handover' ? null : file } : stage
}

function phase(stages: ManuscriptStage[], id: ManuscriptPhaseId, label: string): ManuscriptPhase | null {
  const own = stages.filter(stage => stage.phase === id)
  if (own.length === 0) return null

  return { id, label, done: own.filter(stage => FINISHED.includes(stage.state)).length, total: own.length }
}

// "paper1-just-dna-lite" in a folder "v0.6" reads "Paper 1 v0.6".
// Names and folders that say nothing about which manuscript it is, and the numbered heads a name may open with.
const GENERIC = /^(manuscripts?|papers?|main|draft|article|ms|text|index|preprint|submission|docs?|reviews?|latex|tex|src|v?\d+(\.\d+)*)$/i
const VERSION = /^v?\d+(\.\d+)*$/i
const NUMBERED = /^(paper|chapter|manuscript|article|study|part|ms)[-_ ]?(\d+)(?:[-_ ]+(.*))?$/i

// The paper's own name, from its title: the short name before the colon ("Just-DNA-Lite: a Local-First Platform
// ..." reads "Just-DNA-Lite"); null where the title opens with a sentence rather than a name.
export function paperName(title: string | null | undefined): string | null {
  const head = /^([^:]+):\s/.exec(title ?? '')?.[1]?.trim() ?? ''

  return head && head.length <= 40 && head.split(/\s+/).length <= 4 ? head : null
}

// Which manuscript the run is about, short enough for the band: the paper's own name from its title, else the
// file's name ("paper1-just-dna-lite" reads "Paper 1 just-dna-lite"), the project's folder in place of a name
// that says nothing ("manuscript"); then the project's version folder. Never the kind of paper it is: one
// author's two software papers would read the same.
export function runLabel(data: RunJson, title: string | null = null): string {
  const original = data.inputs?.[0]?.original ?? ''
  const parts = original.split(/[\\/]/).filter(Boolean)
  const stem = (parts.at(-1) ?? '').replace(/\.[^.]+$/, '')
  const head = NUMBERED.exec(stem)
  const numbered = head ? `${head[1]![0]!.toUpperCase()}${head[1]!.slice(1).toLowerCase()} ${head[2]}` : ''
  const rest = head ? (head[3] ?? '') : stem
  const folder = parts.slice(0, -1).reverse().find(part => !GENERIC.test(part) && !part.startsWith('.')) ?? ''
  const file = !rest || GENERIC.test(rest) ? [folder, numbered].filter(Boolean).join(' ') : [numbered, rest].filter(Boolean).join(' ')
  const name = paperName(title) ?? file
  const version = (data.context?.project_root ?? '').split(/[\\/]/).at(-1) ?? ''

  return `${name || stem || data.run_id}${VERSION.test(version) ? ` ${version}` : ''}`
}

// The manuscript's title from its text: LaTeX's \title{} (else a class's own \...title{}), else a Markdown
// file's front matter `title:` or its first heading; markup and comments taken out.
export function manuscriptTitle(text: string, name: string): string | null {
  let found: string | undefined
  if (/\.tex$/i.test(name)) {
    const braced = '\\s*(?:\\[[^\\]]*\\])?\\s*\\{((?:[^{}]|\\{[^{}]*\\})*)\\}'
    found = new RegExp(`\\\\title${braced}`).exec(text)?.[1] ?? new RegExp(`\\\\[A-Za-z@]+title${braced}`).exec(text)?.[1]
  } else {
    const front = /^---\r?\n([\s\S]*?)\r?\n---/.exec(text)?.[1] ?? ''
    found = /^title:\s*["']?(.+?)["']?\s*$/m.exec(front)?.[1] ?? /^#\s+(.+)$/m.exec(text)?.[1]
  }
  const title = (found ?? '')
    .replace(/<!--[\s\S]*?-->/g, '')
    .replace(/\\\\|\\[A-Za-z]+\*?/g, ' ')
    .replace(/[{}*`]/g, '')
    .replace(/\s+/g, ' ')
    .trim()

  return title || null
}

function settings(data: RunJson): ManuscriptSetting[] {
  const effective = data.context?.effective ?? {}
  const sources = data.context?.sources ?? {}
  const list: ManuscriptSetting[] = Object.entries(effective).map(([key, value]) => ({
    key,
    value,
    source: sources[key] ?? null,
    meaning: MEANINGS[key]?.[value] ?? '',
  }))
  const project = data.context?.project
  if (project?.readers?.length) {
    list.push({ key: 'readers', value: project.readers.map(r => r.split(':')[0]!.trim()).join(', '), source: 'project', meaning: 'the story panel' })
  }
  if (project?.other_models?.length) {
    list.push({ key: 'other models', value: project.other_models.join(', '), source: 'project', meaning: 'panels also read on these' })
  }

  return list
}

function outputs(g: Gathered): ManuscriptOutput[] {
  const list: ManuscriptOutput[] = [{ key: 'index', label: 'Run index', path: `${g.runPath}/README.md` }]
  const edits = g.data.context?.effective?.edits
  const manuscript = g.data.versions?.at(-1)?.new ?? g.data.inputs?.[0]?.original
  if (manuscript && edits !== 'none') list.push({ key: 'manuscript', label: 'Manuscript (edited live)', path: manuscript })
  const latest = Object.values(g.data.skills)
    .flatMap(skill => skill.changes)
    .sort((a, b) => (time(a.recorded_at) ?? 0) - (time(b.recorded_at) ?? 0))
    .at(-1)
  if (latest) list.push({ key: 'latest-edit', label: `Latest edit (${latest.section})`, path: `${g.runPath}/${latest.path}` })
  for (const [key, label, path] of [
    ['dashboard', 'Dashboard', g.files.dashboard],
    ['corrected', 'Corrected version', g.files.corrected],
    ['word', 'Word review', g.files.word],
    ['workbook', 'Changes workbook', g.files.workbook],
  ] as const) {
    if (path) list.push({ key, label, path })
  }

  return list
}

// Where the authors' to-do marks are kept: STEM.todo.json beside the manuscript, where runs.py handover puts the
// dashboard (collect.py `marks_path`); a connected manuscript's in the project folder, named after its reading copy.
export function marksPath(data: RunJson): string | null {
  const source = data.inputs?.[0]
  if (!source?.original) return null
  const cut = Math.max(source.original.lastIndexOf('/'), source.original.lastIndexOf('\\'))
  const root = data.context?.project_root
  const folder = source.remote && root ? root : cut < 0 ? '.' : source.original.slice(0, cut) || '/'
  const stem = source.original.slice(cut + 1).replace(/(.)\.[^.]+$/, '$1')

  return `${folder.replace(/[\\/]+$/, '')}/${stem}.todo.json`
}

// The marks file the Decisions pane shares with the dashboard's To-do tab, once the dashboard's inventory lists the
// decisions: from then on both list the same decisions under the same IDs.
export function marksFile(data: RunJson, findings: Record<string, FindingsSummary>): string | null {
  return findings[DASHBOARD] ? marksPath(data) : null
}

const MARK_KINDS: readonly string[] = ['decision', 'question', 'proposal', 'problem']

// STEM.todo.json as read, or null where it is not a marks file the To-do tab wrote (dashboard.html's own check).
export function parseMarks(parsed: unknown): MarksFile | null {
  if (typeof parsed !== 'object' || parsed === null) return null
  const body = parsed as { schema_version?: unknown; manuscript?: unknown; marks?: unknown }
  if (body.schema_version !== 1 || !Array.isArray(body.marks)) return null
  const isMark = (one: unknown) => {
    const m = one as Partial<Record<keyof ManuscriptTodoMark, unknown>> | null
    return (
      typeof m === 'object' &&
      m !== null &&
      typeof m.run_id === 'string' &&
      typeof m.id === 'string' &&
      MARK_KINDS.includes(String(m.kind)) &&
      (m.mark === 'approved' || m.mark === 'redundant')
    )
  }
  if (!body.marks.every(isMark)) return null

  return {
    schema_version: 1,
    manuscript: typeof body.manuscript === 'string' ? body.manuscript : '',
    marks: body.marks as ManuscriptTodoMark[],
  }
}

const markKey = (m: Pick<ManuscriptTodoMark, 'run_id' | 'kind' | 'id'>) => `${m.run_id}:${m.kind}:${m.id}`

// The mark the To-do tab saves for a decision (its `markOf`): what the decision said, so a later run whose IDs are
// its own still recognises it.
export function todoMark(
  runId: string,
  one: ManuscriptDecision,
  mark: ManuscriptTodoMark['mark'],
  reason: string,
  markedAt: string,
): ManuscriptTodoMark {
  return {
    run_id: runId,
    kind: one.kind,
    id: one.id,
    mark,
    reason,
    marked_at: markedAt,
    summary: one.summary,
    section: one.section ?? '',
    category: '',
    quote: one.quote,
    action: one.action ?? '',
    before: null,
    after: null,
    anchor: null,
    finding_ids: one.findingIds,
  }
}

// The marks file with one item's mark put in, or taken out where `mark` is null, every other mark kept as it was;
// the oldest first, as the To-do tab writes it.
export function withMark(
  file: MarksFile | null,
  manuscript: string,
  item: Pick<ManuscriptTodoMark, 'run_id' | 'kind' | 'id'>,
  mark: ManuscriptTodoMark | null,
): MarksFile {
  const others = (file?.marks ?? []).filter(one => markKey(one) !== markKey(item))
  const marks = [...others, ...(mark ? [mark] : [])].sort((a, b) =>
    String(a.marked_at ?? '').localeCompare(String(b.marked_at ?? '')),
  )

  return { schema_version: 1, manuscript: file?.manuscript || manuscript, marks }
}

// `text` cut wherever `sep` (a sticky regex) matches outside brackets and quotes, so "(a, b)" stays one piece.
function splitTop(text: string, sep: RegExp): string[] {
  const parts: string[] = []
  // curly apostrophes are left out: "the authors’ note" is no quotation
  const open = '([{“'
  const close = ')]}”'
  let depth = 0
  let isQuoted = false
  let from = 0
  for (let at = 0; at < text.length; at += 1) {
    const ch = text[at]!
    if (open.includes(ch)) depth += 1
    else if (close.includes(ch)) depth = Math.max(0, depth - 1)
    else if (ch === '"') isQuoted = !isQuoted
    if (depth > 0 || isQuoted) continue
    sep.lastIndex = at
    const found = sep.exec(text)
    if (!found || found[0].length === 0) continue
    parts.push(text.slice(from, at))
    from = at + found[0].length
    at = from - 1
  }
  parts.push(text.slice(from))

  return parts
}

// "Choose:" or "Choose between" opens a list; "Choose a licence" and "Decide whether" do not
const LISTED = /^(?:choose|pick|decide)(?:\s+(?:between|among|one of)\s+|\s*:\s*)/i

// The alternatives one sentence lists, or none. "Choose: a, b, or c" and "x: a, b, or c" list three; "Either a, or
// b", "a, or b" and "a; or, narrower, b" list two. A plain "a or b" without a comma is read as one suggestion: the
// "or" may join two words of it.
function alternatives(sentence: string): string[] {
  let text = sentence.trim().replace(/[.;,\s]+$/, '')
  const colon = splitTop(text, /:\s+/y)
  const isListed = LISTED.test(text) || colon.length === 2
  if (LISTED.test(text)) text = text.replace(LISTED, '')
  else if (colon.length === 2) text = colon[1]!
  const isEither = /^either\s+/i.test(text)
  text = text.replace(/^either\s+/i, '')
  let parts = splitTop(text, /\s*;\s*(?:or|otherwise)\b,?\s*/iy)
  if (parts.length < 2) {
    parts = splitTop(text, /,\s*or\s+/iy)
    if (parts.length >= 2 && isListed) parts = [...splitTop(parts[0]!, /,\s*/y), ...parts.slice(1)]
  }
  if (parts.length < 2 && isListed) {
    const listed = splitTop(text, /,\s*/y)
    parts = [...listed.slice(0, -1), ...splitTop(listed.at(-1)!, /\s+or\s+/iy)]
  }
  if (parts.length < 2 && isEither) {
    const two = splitTop(text, /\s+or\s+/iy)
    if (two.length === 2) parts = two
  }
  const options = parts
    .map(one => one.trim().replace(/^(?:or|either|else|otherwise)\b,?\s*/i, '').replace(/[.;,\s]+$/, ''))
    .map(one => one.charAt(0).toUpperCase() + one.slice(1))
  if (options.length < 2 || options.length > 6 || options.some(one => !one)) return []

  return options
}

// The answers the authors can pick for a decision when its findings.json lists no `options` (an older run, or
// a stage that wrote none): the alternatives the first sentence of its action that lists some names,
// else those of its summary, else the action alone. A sentence ends at a full stop before a capital,
// outside brackets.
export function decisionOptions(action: string | null | undefined, summary?: string | null): string[] {
  for (const text of [action, summary]) {
    if (!text?.trim()) continue
    for (const sentence of splitTop(text.trim(), /\.\s+(?=[A-Z“"(])/y)) {
      const found = alternatives(sentence)
      if (found.length) return found
    }
  }
  const alone = action?.trim()

  return alone ? [alone] : []
}

// A mark's reason without the option an earlier press of the pane put in front of it.
export function ownReason(was: string): string {
  if (!was.startsWith('Chose: ')) return was
  const at = was.indexOf(' — ')

  return at < 0 ? '' : was.slice(at + 3)
}

// The reason a mark carries for an option the pane chose: its words, and the reason the To-do tab gave before, if
// any, after them. A single suggestion needs no words: approved says it.
export function optionReason(one: ManuscriptDecision, option: number, was: string): string {
  const earlier = ownReason(was)
  if (one.options.length < 2) return earlier
  const chosen = `Chose: ${one.options[option - 1] ?? ''}`

  return earlier ? `${chosen} — ${earlier}` : chosen
}

function decisions(g: Gathered, stages: ManuscriptStage[]): ManuscriptDecision[] {
  const label = new Map(stages.map(stage => [stage.id, stage.label]))
  // this run's marks by kind and ID; of two marks on one item, the later wins
  const own = new Map<string, ManuscriptTodoMark>()
  for (const one of g.marks ?? []) {
    if (one.run_id !== g.data.run_id) continue
    const was = own.get(markKey(one))
    if (!was || String(one.marked_at ?? '') > String(was.marked_at ?? '')) own.set(markKey(one), one)
  }
  const markOf = (kinds: ManuscriptTodoMark['kind'][], id: string): ManuscriptDecision['mark'] => {
    const found = kinds.map(kind => own.get(markKey({ run_id: g.data.run_id, kind, id }))).find(Boolean)
    return found ? { mark: found.mark, reason: found.reason ?? '', markedAt: found.marked_at ?? '' } : null
  }
  // an answer recorded before the dashboard stage stands under the stage's id (ST-7), which the adjudicated decision
  // (D3) links: it is the decision's, unless two such marks disagree (dashboard.py `own_mark`)
  const earlierMark = (ids: string[]): ManuscriptDecision['mark'] => {
    const given = [...new Set(ids)].map(id => markOf(['decision'], id)).filter(one => one !== null)
    return given.length && given.every(one => one.mark === given[0]!.mark && one.reason === given[0]!.reason) ? given[0]! : null
  }
  const list: ManuscriptDecision[] = []
  // once the dashboard has adjudicated the stages' findings, its inventory is the one list without repeats
  const inventory = g.findings[DASHBOARD]
  const sources = inventory ? [[DASHBOARD, inventory] as const] : Object.entries(g.findings)
  for (const [skill, found] of sources) {
    for (const one of found.decisions) {
      list.push({
        id: one.id,
        kind: 'decision',
        stage: label.get(skill) ?? skill,
        summary: one.summary,
        section: one.section || null,
        detail: one.detail || null,
        action: one.action || null,
        options: one.options ?? decisionOptions(one.action, one.summary),
        optionTexts: one.options ? (one.optionTexts ?? []) : [],
        quote: one.quote || null,
        findingIds: one.findingIds,
        stageIds: one.stageIds ?? [],
        mark: markOf(['decision'], one.id) ?? earlierMark([...one.findingIds, ...(one.stageIds ?? [])]),
      })
    }
  }
  // the To-do tab lists a question on an applied edit, else on a proposal
  for (const one of g.files.questions) {
    list.push({
      id: one.id,
      kind: 'question',
      stage: 'Corrected version',
      summary: one.question,
      section: null,
      detail: null,
      action: null,
      options: [],
      optionTexts: [],
      quote: null,
      findingIds: [],
      stageIds: [],
      mark: markOf(['question', 'proposal'], one.id),
    })
  }

  return list
}

// Each decision's address, the same across refreshes: its run, kind and id, made unique where two share them. Not
// its stage: once the dashboard's inventory lists the decisions every stage reads "Dashboard", and an address with
// the stage in it would lose every answer given before.
export function decisionKeys(runId: string, list: ManuscriptDecision[]): string[] {
  const seen = new Set<string>()
  return list.map((one, n) => {
    let key = `${runId}:${one.kind}:${one.id || n}`
    if (seen.has(key)) key = `${key}#${n}`
    seen.add(key)
    return key
  })
}

// The answers with each one this run's list no longer addresses moved to the decision that now holds it: the same
// id, or the adjudicated decision that links the stage's finding it answered (ST-7 in D3), when that decision has no
// answer of its own. Answers kept under older panes' addresses (run, stage, id) move the same way.
// Null when nothing moves.
export function carryAnswers(
  view: ManuscriptRunView,
  given: Record<string, ManuscriptAnswer>,
): Record<string, ManuscriptAnswer> | null {
  const keys = decisionKeys(view.runId, view.decisions)
  const current = new Set(keys)
  const next = { ...given }
  let isMoved = false
  for (const [key, answer] of Object.entries(given)) {
    if (current.has(key) || !key.startsWith(`${view.runId}:`)) continue
    const id = key.split(':').at(-1)!.replace(/#\d+$/, '')
    const n = view.decisions.findIndex((one, i) => !next[keys[i]!] && (one.id === id || one.findingIds.includes(id)))
    if (n < 0) continue
    next[keys[n]!] = answer
    delete next[key]
    isMoved = true
  }

  return isMoved ? next : null
}

const where = (one: ManuscriptDecision) => `${one.id}${one.section ? ` (${one.section})` : ''}`

// The one message the Decisions pane sends with the answers not sent yet, in the person's words: what to go
// ahead with and what to leave, each named so Claude finds it in the run without the pane.
export function answersMessage(view: ManuscriptRunView, answers: Record<string, ManuscriptAnswer>): string {
  const keys = decisionKeys(view.runId, view.decisions)
  const chosen = (choice: ManuscriptAnswer['choice']) =>
    view.decisions.filter((_, n) => answers[keys[n]!]?.choice === choice && !answers[keys[n]!]!.isSent)
  const picked = view.decisions
    .map((one, n) => ({ one, answer: answers[keys[n]!] }))
    .filter(({ answer }) => answer?.choice === 'option' && !answer.isSent)
  const ahead = chosen('go-ahead')
  const leave = chosen('leave')
  const lines = [`My answers to the decisions the ${view.label} manuscript run left for me (run folder ${view.runPath}):`]
  if (picked.length) {
    lines.push('', 'Do this:')
    for (const { one, answer } of picked) {
      const text = answer!.optionText || one.options[(answer!.option ?? 1) - 1] || one.action || ''
      const which = one.options.length > 1 ? `option ${answer!.option} of ${one.options.length}` : 'as suggested'
      lines.push(`- ${where(one)}: ${one.summary} Chosen (${which}): ${text}`)
    }
  }
  if (ahead.length) {
    lines.push('', 'Go ahead:')
    for (const one of ahead) lines.push(`- ${where(one)}: ${one.summary}${one.action ? ` Suggested: ${one.action}` : ''}`)
  }
  if (leave.length) {
    lines.push('', 'Leave as it is:')
    for (const one of leave) lines.push(`- ${where(one)}: ${one.summary}`)
  }
  if (view.todo && keys.some(key => answers[key]?.markedAt && !answers[key]!.isSent)) {
    lines.push(
      '',
      `They are marked in ${view.todo.path} too (a chosen option or go ahead as approved, leave as redundant), where the dashboard's To-do tab and the next run read them.`,
    )
  }
  const asks: string[] = []
  if (picked.length) asks.push('Make the chosen changes in the manuscript, each as the option I chose says')
  if (ahead.length) asks.push(`${picked.length ? 'make' : 'Make'} the go-ahead changes, taking the option you recommend where a suggestion offers a choice`)
  lines.push(
    '',
    asks.length
      ? `${asks.join(', and ')}, and tell me which need something only I can do.${leave.length ? ' Change nothing for the ones to leave.' : ''}`
      : 'Change nothing for these.',
  )

  return lines.join('\n')
}

// What one passage of an option says, in labelled parts: the pane draws them, a prompt writes them as lines.
export function optionTextParts(one: ManuscriptOptionText): [string, string][] {
  const parts: [string, string][] = []
  if (one.now) parts.push(['Shown now', one.now], ['Instead', one.instead ?? ''])
  if (one.unchanged) parts.push(['No text changes; the passage stays', one.before ?? ''])
  else if (one.before && one.after) parts.push(['The text now', one.before], ['It would read', one.after])
  else if (one.before) parts.push([one.now ? 'The text it concerns' : 'This text would go', one.before])
  else if (one.after) parts.push(['Added after', one.anchor ?? ''], ['The new text', one.after])

  return parts
}

// The options as a prompt gives them: each numbered, with the texts it changes whole.
function optionLines(one: ManuscriptDecision): string[] {
  if (one.options.length < 2) return []
  return [
    'The options:',
    ...one.options.flatMap((text, i) => [
      `${i + 1}. ${text}`,
      ...one.optionTexts
        .filter(t => t.option === i + 1)
        .flatMap(t => [`   ${t.section}`, ...optionTextParts(t).map(([label, said]) => `   ${label}: ${said}`)]),
    ]),
  ]
}

// How Claude records an answer the person gave in conversation: the Decisions pane and the To-do tab read only the
// marks file, so a decision answered in a chat stays open everywhere until it is marked there.
export function markInstruction(view: ManuscriptRunView, one: Pick<ManuscriptDecision, 'id' | 'kind'>): string {
  const kind = one.kind === 'decision' ? '' : ` --kind ${one.kind}`
  return (
    `Once I have answered, record my answer so the Decisions pane and the dashboard's To-do tab stop listing ${one.id}: ` +
    `run the manuscript-skills plugin's skills/manuscript-dashboard/scripts/todo.py as ` +
    `\`uv run --script todo.py mark "${view.runPath}" ${one.id}${kind} --mark approved --reason "Chose: <the option, or my words>"\`` +
    `, or with --mark redundant if I leave the text as it is.`
  )
}

// What "Write answer" puts in the prompt box: the decision, named, for the person to finish in their own words, after
// the line that has Claude mark it answered.
export function answerDraft(view: ManuscriptRunView, one: ManuscriptDecision): string {
  const options = optionLines(one)
  return `${markInstruction(view, one)}\n${options.length ? `${options.join('\n')}\n` : ''}On decision ${where(one)} of the ${view.label} manuscript run (${view.runPath}), "${one.summary}": `
}

// What "Ask me in a new session" sends Claude, in the person's words: start a session of its own for this one
// decision, titled with the paper's name, with a brief that holds everything it needs, so this session gives it
// nothing it found and keeps on with its own work.
export function sessionRequest(view: ManuscriptRunView, one: ManuscriptDecision): string {
  const short = one.summary.length > 60 ? `${one.summary.slice(0, 59).trimEnd()}…` : one.summary
  const brief = [
    `Ask me, the author, about one decision the ${view.label} manuscript run left for me, then make the change I choose.`,
    '',
    `The paper: ${view.title ? `"${view.title}"` : view.label}, called ${view.label} here.${view.manuscript ? ` File: ${view.manuscript}.` : ''}`,
    `Run folder: ${view.runPath} (the findings behind the decision are in its stages' findings.json).`,
    `Decision ${one.id}, from ${one.stage}${one.section ? `, section ${one.section}` : ''}: ${one.summary}`,
    ...(one.detail ? [`Why: ${one.detail}`] : []),
    ...(one.action ? [`Suggested: ${one.action}`] : []),
    ...optionLines(one),
    '',
    'Read that section of the manuscript first. Then ask me the decision as one question, with the options and the ' +
      'one you recommend. Under each option show me, whole and word for word, the section, the text as it stands now ' +
      'and the text as it would read; where an option changes no text, say so and quote the passage it leaves; for a ' +
      'figure or a move, name what is shown now and what would replace it. Make the change I choose in the ' +
      'manuscript file and tell me what changed. Call the paper by its name, never by what kind of paper it is.',
    markInstruction(view, one),
  ]

  return [
    `Start a new Claude Code session that asks me about decision ${one.id} of the ${view.label} manuscript run. Title it "${view.label} · ${one.id}: ${short}" and give it the brief below as it stands. If no new session can be started here, ask me about it in this one instead.`,
    '',
    ...brief,
  ].join('\n')
}

// A pane's title names the manuscript: the pane also opens in a session of another folder than the paper's (one that
// ran runs.py on it, or was shown it), and "run" alone did not say whose run it was.
export const paneTitle = (name: string, kind: 'run' | 'decisions', view: Pick<ManuscriptRunView, 'label'> | null): string =>
  view?.label ? `${name} · ${kind}: ${view.label}` : `${name} · ${kind}`

export function buildView(g: Gathered): ManuscriptRunView {
  const { data } = g
  const edits = data.context?.effective?.edits
  const isFull = COORDINATOR in data.skills
  const known = new Set([...REVIEW, ...EDITING, ...ASSEMBLY].map(([id]) => id).concat(COORDINATOR))

  // with a plan, the stages it names and any the run recorded besides; without one, the full workflow's
  const plan = data.plan?.length ? new Set(data.plan) : null
  const steps = data.skills[COORDINATOR]?.stages ?? {}
  const isNamed = (id: string) => id in data.skills || id in steps || Boolean(plan?.has(id))
  const started = time(data.started_at)
  const review = REVIEW.filter(([id]) => isNamed(id)).map(([id, label]) => fromSkill(g, id, label, 'review', started))
  const others = [...new Set([...Object.keys(data.skills), ...(data.plan ?? [])])]
    .filter(id => !known.has(id))
    .map(id => fromSkill(g, id, id.replace(/^manuscript-/, '').replaceAll('-', ' '), 'review', started))
  // the editing stages run one after another, each from where the one before it left off
  let since: number | null = null
  const editing = EDITING.filter(([id]) => (plan ? isNamed(id) : isFull || id in data.skills)).map(([id, label]) => {
    const stage = id === 'revise' ? revise(g, edits) : fromSkill(g, id, label, 'editing', since)
    if (stage.state !== 'pending') since = endOf(data, id) ?? since
    return stage
  })
  const hasDashboard = plan ? isNamed(DASHBOARD) : isFull || DASHBOARD in data.skills
  // the Word review and the changes workbook are the dashboard stage's files, not stages of a plan
  const built = ASSEMBLY.filter(([id]) =>
    plan ? (id === 'word' || id === 'workbook' ? hasDashboard : isNamed(id)) : hasDashboard,
  ).map(([id, label]) => assembly(g, id, label))
  const stages = [...review, ...others, ...editing, ...built]

  const coordinator = data.skills[COORDINATOR]
  const isFinished = coordinator
    ? FINISHED.includes(STATUS[coordinator.status] ?? 'running') || (data.handover?.length ?? 0) > 0
    : Object.values(data.skills).every(skill => FINISHED.includes(STATUS[skill.status] ?? 'running'))
  // nothing records "started" yet: the first stage still to do after the finished ones is the next
  if (!isFinished && !stages.some(stage => stage.phase !== 'review' && stage.state === 'running')) {
    const next = stages.find(stage => stage.phase !== 'review' && stage.state === 'pending')
    if (next) next.state = 'next'
  }
  const running = stages.filter(stage => stage.state === 'running')
  const current = (running.find(stage => stage.phase !== 'review') ?? running[0] ?? stages.find(s => s.state === 'next'))?.label ?? null

  const list = decisions(g, stages)
  const todo = marksFile(data, g.findings)
  // the dashboard's inventory once it exists; before, each stage's own count, read or recorded by `finish`
  const inventory = g.findings[DASHBOARD]
  const held =
    (inventory
      ? inventory.decisions.length
      : stages.filter(stage => stage.id !== DASHBOARD).reduce((sum, stage) => sum + (stage.held ?? 0), 0)) +
    g.files.questions.length
  const times = Object.values(data.skills).flatMap(records)
  const manuscript = data.versions?.at(-1)?.new ?? data.inputs?.[0]?.original ?? null

  return {
    runPath: g.runPath,
    runId: data.run_id,
    label: runLabel(data, g.title ?? null),
    title: g.title ?? null,
    manuscript,
    folder: data.context?.project_root || (manuscript && /[\\/]/.test(manuscript) ? manuscript.replace(/[\\/][^\\/]*$/, '') || '/' : null),
    startedAt: time(data.started_at),
    lastRecordAt: times.length ? Math.max(...times) : null,
    stages,
    phases: [
      phase(stages, 'review', 'Review'),
      phase(stages, 'editing', 'Editing'),
      phase(stages, 'assembly', 'Assembly'),
    ].filter((one): one is ManuscriptPhase => one !== null),
    settings: settings(data),
    outputs: outputs(g),
    referees: g.referees,
    decisions: list,
    todo: todo ? { path: todo, manuscript: data.inputs?.[0]?.original.split(/[\\/]/).at(-1) ?? '' } : null,
    waitingFor: data.waiting
      ? { since: time(data.waiting.since), questions: data.waiting.questions ?? [] }
      : null,
    isWaiting: Boolean(data.waiting) || (isFinished && list.length > 0),
    isPlanned: plan !== null,
    isFinished,
    current,
    editsApplied: Object.values(data.skills).reduce((sum, skill) => sum + skill.changes.length, 0),
    held,
    dashboard: g.files.dashboard,
    setup: setupNotes(data),
  }
}

// What the authors could set up for a better run: each stage's `setup` issues (runs.py issue --kind setup), a
// message once however many stages recorded it. The run never waits for them.
function setupNotes(data: RunJson): { skill: string; message: string }[] {
  const seen = new Set<string>()
  return Object.entries(data.skills).flatMap(([skill, entry]) =>
    (entry.issues ?? [])
      .filter(issue => issue.kind === 'setup' && !seen.has(issue.message) && Boolean(seen.add(issue.message)))
      .map(issue => ({ skill, message: issue.message })),
  )
}

// A venue id as the journal spells its name: iscience -> iScience, jamia-open -> JAMIA Open.
const SPELLED: Record<string, string> = { iscience: 'iScience', jamia: 'JAMIA', plos: 'PLOS', bmc: 'BMC', nar: 'NAR', elife: 'eLife', peerj: 'PeerJ', gigascience: 'GigaScience', nargab: 'NARGAB' }
export function journal(venue: string): string {
  return venue
    .split(/[-_ ]+/)
    .map(word => SPELLED[word.toLowerCase()] ?? `${word.charAt(0).toUpperCase()}${word.slice(1)}`)
    .join(' ')
}

// Seats by venues, from the peer-review stage's reports: each seat's recommendation per journal.
export function refereeGrid(
  reports: { seat?: string; recommendations?: { venue?: string; recommendation?: string }[] }[],
): ManuscriptReferees | null {
  const venues: string[] = []
  for (const report of reports) {
    for (const one of report.recommendations ?? []) {
      if (one.venue && !venues.includes(one.venue)) venues.push(one.venue)
    }
  }
  if (venues.length === 0) return null
  const seats = reports
    .filter(report => report.seat)
    .map(report => ({
      seat: report.seat!,
      cells: venues.map(venue => {
        const said = report.recommendations?.find(one => one.venue === venue)?.recommendation
        return said ? said.replace(/-revision$/, '') : null
      }),
    }))

  return { venues: venues.map(journal), seats }
}

// One findings*.json, counted: findings, proposals, and the decisions only the authors can make. In the dashboard's
// inventory these are the ones its To-do tab lists (dashboard.py `decision_list`, `todo_items`): the adjudication's
// decisions, then each `decision: true` finding none of them links and that was not dismissed; each with the
// sections of the findings behind it and their first passage, detail and action.
export function summarizeFindings(parsed: unknown): FindingsSummary | null {
  if (typeof parsed !== 'object' || parsed === null) return null
  const body = parsed as { findings?: unknown; changes?: unknown; decisions?: unknown }
  if (!Array.isArray(body.findings)) return null
  type Finding = {
    id?: string
    summary?: string
    section?: string
    detail?: string
    action?: string
    quote?: string | null
    decision?: boolean
    assessment?: string
    options?: unknown
    option_texts?: unknown
    sources?: unknown
  }
  type Decision = { id?: string; summary?: string; finding_ids?: unknown; options?: unknown; option_texts?: unknown }
  const findings = body.findings as Finding[]
  const adjudicated = Array.isArray(body.decisions) ? (body.decisions as Decision[]) : []
  const text = (value: unknown) => (typeof value === 'string' && value.trim() ? value : undefined)
  const idsOf = (one: Decision) => (Array.isArray(one.finding_ids) ? one.finding_ids.map(String) : [])
  // two to six sentences, as stage_check requires; anything else is not read as options
  const listOf = (value: unknown) =>
    Array.isArray(value) && value.length >= 2 && value.length <= 6 && value.every(o => typeof o === 'string' && o.trim())
      ? (value as string[]).map(o => o.trim())
      : undefined
  const textsOf = (value: unknown) =>
    (Array.isArray(value) ? value : []).filter(
      (t): t is ManuscriptOptionText =>
        typeof t === 'object' && t !== null && typeof t.option === 'number' && typeof t.section === 'string',
    )
  const sourcesOf = (one: Finding) =>
    (Array.isArray(one.sources) ? one.sources : []).map(s => String((s as { id?: unknown } | null)?.id ?? '')).filter(Boolean)
  const linked = new Set(adjudicated.flatMap(idsOf))
  const byId = new Map(findings.map(one => [String(one.id ?? ''), one]))
  const listed = [
    ...adjudicated.map(one => ({
      id: String(one.id ?? ''),
      summary: String(one.summary ?? ''),
      findingIds: idsOf(one),
      own: listOf(one.options),
      ownTexts: textsOf(one.option_texts),
    })),
    ...findings
      .filter(one => one.decision === true && one.assessment !== 'dismissed' && !linked.has(String(one.id ?? '')))
      .map(one => ({ id: String(one.id ?? ''), summary: String(one.summary ?? ''), findingIds: [String(one.id ?? '')], own: undefined, ownTexts: [] })),
  ]

  return {
    findings: findings.length,
    proposals: Array.isArray(body.changes) ? body.changes.length : 0,
    decisions: listed.map(({ own, ownTexts, ...one }) => {
      const behind = one.findingIds.map(id => byId.get(id)).filter((f): f is Finding => f !== undefined)
      const first = (field: 'quote' | 'detail' | 'action') => behind.map(f => text(f[field])).find(Boolean)
      // the texts of the same record the options come from
      const source = own ? undefined : behind.find(f => listOf(f.options))
      const options = own ?? listOf(source?.options)
      const optionTexts = own ? ownTexts : textsOf(source?.option_texts)
      const stageIds = [...new Set(behind.flatMap(sourcesOf))].filter(id => !one.findingIds.includes(id))
      return {
        ...one,
        ...(options ? { options } : {}),
        ...(optionTexts.length ? { optionTexts } : {}),
        ...(stageIds.length ? { stageIds } : {}),
        section: text([...new Set(behind.map(f => text(f.section)).filter(Boolean))].join(', ')),
        detail: first('detail'),
        action: first('action'),
        quote: first('quote'),
      }
    }),
  }
}

export function duration(ms: number | null, isApprox = false): string {
  if (ms === null || ms < 0) return ''
  const minutes = Math.round(ms / 60000)
  const text = minutes < 1 ? '<1m' : minutes < 60 ? `${minutes}m` : `${Math.floor(minutes / 60)}h ${String(minutes % 60).padStart(2, '0')}m`

  return isApprox ? `~${text}` : text
}

export function counts(stage: ManuscriptStage): string {
  const parts: string[] = []
  if (stage.findings !== null) parts.push(`${stage.findings} findings`)
  if (stage.proposals) parts.push(`${stage.proposals} proposals`)
  if (stage.edits) parts.push(`${stage.edits} edits`)
  if (stage.held) parts.push(`${stage.held} held`)

  return parts.join(' · ')
}

const plural = (n: number, word: string) => `${n} ${word}${n === 1 ? '' : 's'}`

// `open`: the decisions the authors have not answered yet in the Decisions pane; all of them when not given.
export function statusLine(view: ManuscriptRunView, open = view.decisions.length): string {
  const done = view.stages.filter(stage => FINISHED.includes(stage.state)).length
  const parts = [view.label, `${done} of ${view.stages.length} stages`]
  if (view.waitingFor) parts.push(`waits for your answer (${plural(view.waitingFor.questions.length, 'question')})`)
  else if (view.isWaiting) parts.push(open > 0 ? `${plural(open, 'decision')} wait${open === 1 ? 's' : ''} for you` : 'decisions answered')
  else if (view.isFinished) parts.push('finished')
  else if (view.current) {
    const running = view.stages.some(stage => stage.label === view.current && stage.state === 'running')
    parts.push(`${view.current.toLowerCase()} ${running ? 'running' : 'next'}`)
  }
  parts.push(`${view.editsApplied} edits applied`, `${view.held} held`)

  return parts.join(' · ')
}

const RUN_ID_ALL = /\d{8}T\d{6}Z-[0-9a-f]{8}/g
const PATH_START = /^(?:[A-Za-z]:[\\/]|[\\/]|~(?:[\\/]|$))/

// The run folders a runs.py command, or what it printed, may name, the likeliest first. A folder's name may hold
// spaces ("C:\Users\name\OneDrive\Brief Communication final revisions\reviews\<run id>"), so a path is not cut at
// a space: for each run ID, every place on its line where an absolute path could start (the line's start, or after
// a space, a quote or "=") gives one candidate ending at the ID, longest first, none crossing a quote. A relative
// path (the word before the ID, "reviews/<run id>") comes last, joined to `cwd` when one is given. The caller keeps
// the first that holds a run.json.
export function runPathCandidates(said: string, cwd = ''): string[] {
  const found: string[] = []
  const add = (path: string) => {
    if (path && !found.includes(path)) found.push(path)
  }
  for (const line of said.split(/\r?\n/)) {
    for (const id of line.matchAll(RUN_ID_ALL)) {
      const prefix = line.slice(0, (id.index ?? 0) + id[0].length)
      const relative: string[] = []
      for (let at = 0; at < prefix.length; at += 1) {
        if (at > 0 && !/[\s'"=]/.test(prefix[at - 1] ?? '')) continue
        const path = prefix.slice(at)
        if (/['"]/.test(path)) continue
        if (PATH_START.test(path)) add(path)
        else if (!/\s/.test(path)) relative.push(path)
      }
      for (const path of relative) add(cwd ? `${cwd.replace(/[\\/]+$/, '')}/${path}` : path)
    }
  }

  return found
}
