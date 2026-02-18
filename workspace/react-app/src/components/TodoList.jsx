import { useState } from 'react'
import { Button } from '@/components/ui/button'

export function TodoList() {
  const [todos, setTodos] = useState([])
  const [inputValue, setInputValue] = useState('')

  const addTodo = () => {
    if (inputValue.trim() !== '') {
      setTodos([...todos, {
        id: Date.now(),
        text: inputValue.trim(),
        completed: false
      }])
      setInputValue('')
    }
  }

  const toggleTodo = (id) => {
    setTodos(todos.map(todo =>
      todo.id === id ? { ...todo, completed: !todo.completed } : todo
    ))
  }

  const deleteTodo = (id) => {
    setTodos(todos.filter(todo => todo.id !== id))
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      addTodo()
    }
  }

  return (
    <div className="bg-card rounded-xl border border-border p-6 mt-8">
      <h3 className="text-xl font-semibold mb-4">Todo List</h3>
      
      <div className="flex gap-2 mb-4">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Add a new task..."
          className="flex-1 px-4 py-2 border border-input rounded-md bg-background text-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring"
        />
        <Button onClick={addTodo}>Add</Button>
      </div>

      {todos.length === 0 ? (
        <p className="text-muted-foreground text-center py-4">No tasks yet. Add your first task!</p>
      ) : (
        <ul className="space-y-2">
          {todos.map(todo => (
            <li 
              key={todo.id} 
              className={`flex items-center justify-between p-3 rounded-md ${todo.completed ? 'bg-muted' : 'bg-background'}`}
            >
              <div className="flex items-center">
                <input
                  type="checkbox"
                  checked={todo.completed}
                  onChange={() => toggleTodo(todo.id)}
                  className="mr-3 h-4 w-4 text-primary rounded focus:ring-primary"
                />
                <span className={todo.completed ? 'line-through text-muted-foreground' : 'text-foreground'}>
                  {todo.text}
                </span>
              </div>
              <Button 
                variant="ghost" 
                size="sm" 
                onClick={() => deleteTodo(todo.id)}
                className="text-muted-foreground hover:text-foreground"
              >
                Delete
              </Button>
            </li>
          ))}
        </ul>
      )}
      
      {todos.length > 0 && (
        <div className="mt-4 pt-4 border-t border-border text-sm text-muted-foreground">
          <p>{todos.filter(t => !t.completed).length} tasks remaining of {todos.length} total</p>
        </div>
      )}
    </div>
  )
}