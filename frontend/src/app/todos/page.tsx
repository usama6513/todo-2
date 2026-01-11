'use client';

import { useState, useEffect, useCallback } from 'react'; // Import useCallback
import { useAuth } from '../../../context/AuthContext';
import { authFetch } from '../../../services/api';
import AddTodo from '../../../components/AddTodo'; // Import AddTodo component
import TodoItem from '../../../components/TodoItem'; // Import TodoItem component

interface Todo {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
}

export default function TodosPage() {
  const { isAuthenticated, loading: authLoading } = useAuth();
  const [todos, setTodos] = useState<Todo[]>([]);
  const [loadingTodos, setLoadingTodos] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [fetchTrigger, setFetchTrigger] = useState(0); // State to trigger re-fetch

  const fetchTodos = useCallback(async () => {
    if (!isAuthenticated) return;
    setLoadingTodos(true);
    setError(null);
    try {
      const response = await authFetch('/todos/');
      if (response.ok) {
        const data: Todo[] = await response.json();
        setTodos(data);
      } else {
        setError('Failed to fetch todos');
      }
    } catch (err) {
      setError('Network error while fetching todos');
    } finally {
      setLoadingTodos(false);
    }
  }, [isAuthenticated]); // fetchTodos now only depends on isAuthenticated

  useEffect(() => {
    if (!authLoading) {
      if (!isAuthenticated) {
        // Redirect is handled by AuthContext, this is a fallback
        setLoadingTodos(false); 
        return;
      }
      fetchTodos();
    }
  }, [isAuthenticated, authLoading, fetchTodos, fetchTrigger]); // Add fetchTrigger here

  const handleTodoChange = () => {
    setFetchTrigger(prev => prev + 1); // Increment to trigger re-fetch
  };

  if (authLoading || loadingTodos) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>;
  }

  if (error) {
    return <div className="min-h-screen flex items-center justify-center text-red-600">{error}</div>;
  }

  if (!isAuthenticated) {
    // This case should ideally be handled by AuthContext redirecting, but as a safeguard
    return <div className="min-h-screen flex items-center justify-center">Please sign in to view your todos.</div>;
  }

  return (
    <div className="min-h-screen p-8 bg-gray-100">
      <div className="max-w-md mx-auto bg-white rounded-xl shadow-md overflow-hidden md:max-w-2xl">
        <div className="p-8 w-full">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Your Todos</h2>
          <AddTodo onTodoAdded={handleTodoChange} /> {/* Add the AddTodo component */}
          {todos.length === 0 ? (
            <p className="text-gray-500">No todos yet. Add some!</p>
          ) : (
            <ul className="space-y-4 mt-4"> {/* Added mt-4 for spacing */}
              {todos.map((todo) => (
                <TodoItem key={todo.id} todo={todo} onTodoChanged={handleTodoChange} /> // Use TodoItem
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
}
