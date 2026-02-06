import { useState } from 'react';
import { askAgent } from './api';

function App() {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSend = async () => {
        if (!input.trim()) return;

        const userMsg = { role: 'user', text: input };
        setMessages(prev => [...prev, userMsg]);
        setInput('');
        setLoading(true);

        try {
            const response = await askAgent(input);
            const aiMsg = { role: 'ai', text: response.data.answer };
            setMessages(prev => [...prev, aiMsg]);
        } catch (error) {
            console.error("Error conectando con el agente:", error);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{ maxWidth: '600px', margin: 'auto', padding: '20px', fontFamily: 'sans-serif' }}>
            <h1>🤖 Agente Modular 2026</h1>
            <div style={{ border: '1px solid #ccc', height: '400px', overflowY: 'scroll', padding: '10px', marginBottom: '10px' }}>
                {messages.map((m, i) => (
                    <div key={i} style={{ textAlign: m.role === 'user' ? 'right' : 'left', margin: '10px 0' }}>
                        <span style={{ background: m.role === 'user' ? '#007bff' : '#f1f1f1', color: m.role === 'user' ? 'white' : 'black', padding: '8px', borderRadius: '10px' }}>
                            {m.text}
                        </span>
                    </div>
                ))}
                {loading && <p><i>El agente está navegando...</i></p>}
            </div>
            <div style={{ display: 'flex', gap: '10px' }}>
                <input 
                    value={input} 
                    onChange={(e) => setInput(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                    style={{ flex: 1, padding: '10px' }}
                    placeholder="Pregunta algo al agente..."
                />
                <button onClick={handleSend} disabled={loading} style={{ padding: '10px 20px' }}>
                    Enviar
                </button>
            </div>
        </div>
    );
}

export default App;