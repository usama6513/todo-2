'use client';

import { useState } from 'react';
import EditTodo from './EditTodo';
import { authFetch } from '../../services/api';

interface TodoItemProps {
  todo: {
    id: number;
    title: string;
    description: string | null;
    completed: boolean;
  };
  onTodoChanged: () => void; // Callback for any change (update/delete/toggle)
}

export default function TodoItem({ todo, onTodoChanged }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const toggleCompleted = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await authFetch(`/todos/${todo.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ completed: !todo.completed }),
      });

      if (response.ok) {
        onTodoChanged();
      } else {
        const data = await response.json();
        setError(data.detail || 'Failed to toggle todo status');
      }
    } catch (err) {
      setError('Network error while toggling status');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async () => {
    if (!confirm(`Are you sure you want to delete "${todo.title}"?`)) {
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const response = await authFetch(`/todos/${todo.id}`, {
        method: 'DELETE',
      });

      if (response.ok) {
        onTodoChanged(); // Refresh list after deletion
      } else {
        const data = await response.json();
        setError(data.detail || 'Failed to delete todo');
      }
    } catch (err) {
      setError('Network error while deleting todo');
    } finally {
      setLoading(false);
    }
  };

  return (
    <li className="bg-gray-50 p-4 rounded-lg shadow-sm flex items-center justify-between">
      <div className="flex items-center">
        <input
          type="checkbox"
          checked={todo.completed}
          onChange={toggleCompleted}
          disabled={loading}
          className="h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
        />
        <div className="ml-3">
          <h3 className={`text-lg font-semibold ${todo.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
            {todo.title}
          </h3>
          {todo.description && <p className="text-sm text-gray-600">{todo.description}</p>}
        </div>
      </div>
      <div className="flex space-x-2">
        <button
          onClick={() => setIsEditing(true)}
          disabled={loading}
          className="py-1 px-3 text-sm font-medium rounded-md text-indigo-700 bg-indigo-100 hover:bg-indigo-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50"
        >
          Edit
        </button>
        <button
          onClick={handleDelete}
          disabled={loading}
          className="py-1 px-3 text-sm font-medium rounded-md text-red-700 bg-red-100 hover:bg-red-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50"
        >
          Delete
        </button>
      </div>

      {error && <p className="text-red-500 text-sm mt-2">{error}</p>}

      {isEditing && (
        <EditTodo todo={todo} onTodoUpdated={onTodoChanged} onClose={() => setIsEditing(false)} />
      )}
    </li>
  );
}
