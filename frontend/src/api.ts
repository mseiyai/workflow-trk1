export async function writeTask(
  path: string,
  method: 'POST' | 'PATCH',
  body: object,
): Promise<void> {
  const response = await fetch(path, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })

  if (!response.ok) {
    throw new Error(`Could not save task (HTTP ${response.status}).`)
  }
}