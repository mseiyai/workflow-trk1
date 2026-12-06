import { useState } from 'react'
import { writeTask } from './api'
import type { Status } from './types'

type Props = {
  taskId: number
  status: Status
  onSaved: () => void
}

export default function TaskStatusEditor({
  taskId,
  status,
  onSaved,
}: Props) {
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)

  return (
    <div>
      <label>
        Status
        <select
          aria-label={`Status for task ${taskId}`}
          value={status}
          disabled={saving}
          onChange={async (event) => {
            const nextStatus = event.target.value as Status
            setSaving(true)
            setError(null)

            try {
              await writeTask(`/api/tasks/${taskId}`, 'PATCH', {
                status: nextStatus,
              })
              onSaved()
            } catch (caught) {
              setError(
                caught instanceof Error ? caught.message : 'Could not update task.',
              )
            } finally {
              setSaving(false)
            }
          }}
        >
          <option value="pending">Pending</option>
          <option value="in_progress">In progress</option>
          <option value="done">Done</option>
        </select>
      </label>

      {saving && <span role="status">Saving…</span>}
      {error && <p role="alert">{error}</p>}
    </div>
  )
}