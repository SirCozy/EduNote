import React, { useEffect, useState } from 'react';
import axios from 'axios';

function App() {
  const [notes, setNotes] = useState([]);

  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/notes/')
      .then(response => setNotes(response.data))
      .catch(error => console.error(error));
  }, []);

  return (
    <div style={{ padding: '20px' }}>
      <h1>EduNote - Lesson Notes</h1>
      <ul>
        {notes.map(note => (
          <li key={note.id}>
            <strong>{note.subject}:</strong> {note.topic} <br />
            {note.content}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
