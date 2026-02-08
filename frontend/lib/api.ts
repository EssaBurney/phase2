const API_URL = "https://chocogirl-full-stack-todo.hf.space/api";

export async function getTasks(token: string) {
  try {
    const res = await fetch(`${API_URL}/tasks`, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });
    if (!res.ok) throw new Error("Failed to fetch tasks");
    return res.json();
  } catch (err) {
    console.error(err);
    return [];
  }
}

export async function createTask(title: string, description: string, token: string) {
  try {
    const res = await fetch(`${API_URL}/tasks`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ title, description }),
    });
    if (!res.ok) throw new Error("Failed to create task");
    return res.json();
  } catch (err) {
    console.error(err);
    return null;
  }
}

export async function toggleTaskComplete(id: number, token: string) {
  try {
    const res = await fetch(`${API_URL}/tasks/${id}/complete`, {
      method: "PATCH",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });
    if (!res.ok) throw new Error("Failed to toggle task");
    return res.json();
  } catch (err) {
    console.error(err);
    return { id, completed: false };
  }
}

export async function deleteTask(id: number, token: string) {
  try {
    const res = await fetch(`${API_URL}/tasks/${id}`, {
      method: "DELETE",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    });
    if (!res.ok) throw new Error("Failed to delete task");
    return true;
  } catch (err) {
    console.error(err);
    return false;
  }
}
