import { useEffect, useState } from 'react'
import './App.css'
import TaskForm from './TaskForm'
import TaskStatusEditor from './TaskStatusEditor'
import type { Status } from './types'

type Filter = 'all' | Status

type Task = {
  id: number
  title: string
  status: Status
}

type Summary = {
  pending: number
  in_progress: number
  done: number
}

type Dashboard = {
  tasks: Task[]
  summary: Summary
}

function App() {
  const [filter, setFilter] = useState<Filter>('all')
  const [data, setData] = useState<Dashboard | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [refreshVersion, setRefreshVersion] = useState(0)
  const [search, setSearch] = useState('')

  useEffect(() => {
    const controller = new AbortController()
    const query = filter === 'all' ? '' : `?status=${filter}`

    async function loadDashboard() {
      try {
        const [tasksResponse, summaryResponse] = await Promise.all([
          fetch(`/api/tasks${query}`, { signal: controller.signal }),
          fetch(`/api/summary${query}`, { signal: controller.signal }),
        ])

        if (!tasksResponse.ok || !summaryResponse.ok) {
          throw new Error('The API could not load the dashboard.')
        }

        const tasks = (await tasksResponse.json()) as Task[]
        const summary = (await summaryResponse.json()) as Summary

        if (!controller.signal.aborted) {
          setData({ tasks, summary })
        }
      } catch (caught) {
        if (!controller.signal.aborted) {
          setError(
            caught instanceof Error ? caught.message : 'Request failed.',
          )
        }
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false)
        }
      }
    }

    void loadDashboard()

    return () => controller.abort()
  }, [filter, refreshVersion])

  function refresh() {
    setLoading(true)
    setError(null)
    setRefreshVersion((version) => version + 1)
  }

  const visibleTasks = (data?.tasks ?? []).filter((task) =>
    task.title.toLowerCase().includes(search.trim().toLowerCase()),
  )

  return (
    <main aria-busy={loading}>
      <header>
        <h1>workflow-trk1</h1>
        <p>Stationery shop work dashboard</p>
      </header>

      <TaskForm
        onCreated={() => {
          setFilter('all')
          setSearch('')
          refresh()
        }}
      />

      <div className="controls">
        <label>
          Status
          <select
            value={filter}
            onChange={(event) => {
              setLoading(true)
              setError(null)
              setFilter(event.target.value as Filter)
            }}
          >
            <option value="all">All</option>
            <option value="pending">Pending</option>
            <option value="in_progress">In progress</option>
            <option value="done">Done</option>
          </select>
        </label>

        <label>
          Search titles
          <input
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="For example: school"
          />
        </label>

        <button type="button" onClick={refresh} disabled={loading}>
          Refresh
        </button>
      </div>

      <p>Title search narrows the task list only; status totals are unchanged.</p>

      {loading && <p role="status">Loading tasks…</p>}

      {error && (
        <div role="alert">
          <p>{error} Check that the API is running.</p>
          <button type="button" onClick={refresh}>
            Retry
          </button>
        </div>
      )}

      {!loading && !error && data && (
        <>
          <section aria-label="Status totals">
            <h2>Status totals</h2>
            <p>Counts for the selected status.</p>
            <dl className="totals">
              <div><dt>Pending</dt><dd>{data.summary.pending}</dd></div>
              <div><dt>In progress</dt><dd>{data.summary.in_progress}</dd></div>
              <div><dt>Done</dt><dd>{data.summary.done}</dd></div>
            </dl>
          </section>

          <section>
            <h2>Tasks ({visibleTasks.length})</h2>
            {visibleTasks.length === 0 ? (
              <p>No tasks match your filters.</p>
            ) : (
              <ul>
                {visibleTasks.map((task) => (
                  <li key={task.id}>
                    <strong>{task.title}</strong>
                      <TaskStatusEditor
                        taskId={task.id}
                        status={task.status}
                        onSaved={refresh}
                      />
                  </li>
                ))}
              </ul>
            )}
          </section>
        </>
      )}
    </main>
  )
}

export default App
