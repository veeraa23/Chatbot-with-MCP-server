import React, { useState } from 'react';
import './App.css';
import Chatbot from './components/Chatbot';

function App() {
  const [isChatbotOpen, setIsChatbotOpen] = useState(true); // Open by default

  const openChatbot = () => {
    setIsChatbotOpen(true);
  };

  const closeChatbot = () => {
    setIsChatbotOpen(false);
  };

  return (
    <div className="App">
      <Chatbot isOpen={isChatbotOpen} onClose={closeChatbot} onReopen={openChatbot} />
    </div>
  );
}

export default App;
