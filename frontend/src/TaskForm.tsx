import { useState } from 'react'
import { writeTask } from './api'

type Props = {
  onCreated: () => void
}

export default function TaskForm({ onCreated }: Props) {
  const [title, setTitle] = useState('')
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)

  return (
    <form
      className="controls"
      onSubmit={async (event) => {
        event.preventDefault()
        const cleanTitle = title.trim()

        if (!cleanTitle) {
          setError('Enter a task title.')
          return
        }

        setSaving(true)
        setError(null)

        try {
          await writeTask('/api/tasks', 'POST', { title: cleanTitle })
          setTitle('')
          onCreated()
        } catch (caught) {
          setError(
            caught instanceof Error ? caught.message : 'Could not create task.',
          )
        } finally {
          setSaving(false)
        }
      }}
    >
      <label>
        New task title
        <input
          value={title}
          onChange={(event) => setTitle(event.target.value)}
          maxLength={200}
          required
          disabled={saving}
        />
      </label>

      <button type="submit" disabled={saving}>
        {saving ? 'Creating…' : 'Create task'}
      </button>

      {error && <p role="alert">{error}</p>}
    </form>
  )
}