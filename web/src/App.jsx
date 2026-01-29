import { useState, useEffect, useRef } from 'react'
import {
  Play,
  Activity,
  FileText,
  Search,
  Terminal,
  CheckCircle2,
  AlertCircle,
  Clock,
  Newspaper,
  Cpu,
  Feather,
  Loader2
} from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import './App.css'

function App() {
  const [topic, setTopic] = useState('')
  const [status, setStatus] = useState('idle') // idle, running, finished
  const [events, setEvents] = useState([])
  const [article, setArticle] = useState('')
  const [activeAgent, setActiveAgent] = useState(null)

  const wsRef = useRef(null)
  const bottomRef = useRef(null)

  useEffect(() => {
    if (bottomRef.current) {
      bottomRef.current.scrollIntoView({ behavior: 'smooth' });
    }
  }, [events]);

  const startPipeline = () => {
    if (!topic) return
    setStatus('running')
    setEvents([])
    setArticle('')
    setActiveAgent(null)

    const ws = new WebSocket('ws://localhost:8000/ws')
    wsRef.current = ws

    ws.onopen = () => {
      ws.send(JSON.stringify({ topic }))
    }

    ws.onmessage = (event) => {
      const msg = JSON.parse(event.data)

      if (msg.type === 'agent_start') {
        setActiveAgent(msg.data.agent)
        setEvents(prev => [...prev, { type: 'info', text: `Starting ${msg.data.agent}...` }])
      }
      else if (msg.type === 'agent_token') {
        if (msg.data.agent === 'Reporter') {
          setArticle(prev => prev + msg.data.token)
        }
      }
      else if (msg.type === 'agent_complete') {
        setEvents(prev => [...prev, { type: 'success', text: `${msg.data.agent} task completed.` }])
        if (msg.data.agent === 'Reporter') {
          setArticle(msg.data.output)
        }
      }
      else if (msg.type === 'validation_error') {
        setEvents(prev => [...prev, { type: 'error', text: `${msg.data.agent} validation failed: ${msg.data.message}` }])
      }
      else if (msg.type === 'pipeline_complete') {
        setStatus('finished')
        setActiveAgent(null)
        ws.close()
      }
      else if (msg.type === 'error') {
        setEvents(prev => [...prev, { type: 'error', text: `Error: ${msg.data}` }])
      }
    }

    ws.onclose = () => {
      if (status !== 'finished') setStatus('idle')
    }
  }

  return (
    <div className="dashboard">

      {/* LEFT SIDEBAR: CONTROLS & STATUS */}
      <aside className="sidebar">
        <div className="sidebar-header">
          <div className="logo">
            <Cpu className="logo-icon" />
            <span>AgentFlow</span>
          </div>
          <div className="status-indicator" data-status={status}>
            <div className="dot"></div>
            {status === 'idle' ? 'System Ready' : status === 'running' ? 'Processing' : 'Completed'}
          </div>
        </div>

        <div className="control-panel">
          <label>Topic Research</label>
          <div className="input-group">
            <Search className="input-icon" size={18} />
            <input
              type="text"
              placeholder="Enter topic..."
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              disabled={status === 'running'}
              onKeyDown={(e) => e.key === 'Enter' && startPipeline()}
            />
          </div>
          <button
            className="primary-btn"
            onClick={startPipeline}
            disabled={status === 'running' || !topic}
          >
            {status === 'running' ? (
              <div className="dots-loader">
                <span></span><span></span><span></span>
              </div>
            ) : <Play size={18} />}
            <span>{status === 'running' ? ' Processing' : 'Start Agents'}</span>
          </button>
        </div>

        <div className="agents-list">
          <h3>Active Agents</h3>

          <div className={`agent-item ${activeAgent === 'Researcher' ? 'active' : ''} ${events.some(e => e.text.includes('Researcher') && e.type === 'success') ? 'done' : ''}`}>
            <div className="agent-icon-box">
              <Search size={20} />
            </div>
            <div className="agent-details">
              <span className="name">Researcher</span>
              <span className="role">Fact Extraction</span>
            </div>
            {activeAgent === 'Researcher' && <Loader2 size={16} className="status-icon spin" />}
            {events.some(e => e.text.includes('Researcher') && e.type === 'success') && <CheckCircle2 size={16} className="status-icon success" />}
          </div>

          <div className={`agent-item ${activeAgent === 'Summarizer' ? 'active' : ''} ${events.some(e => e.text.includes('Summarizer') && e.type === 'success') ? 'done' : ''}`}>
            <div className="agent-icon-box">
              <FileText size={20} />
            </div>
            <div className="agent-details">
              <span className="name">Summarizer</span>
              <span className="role">Brief Editor</span>
            </div>
            {activeAgent === 'Summarizer' && <Loader2 size={16} className="status-icon spin" />}
            {events.some(e => e.text.includes('Summarizer') && e.type === 'success') && <CheckCircle2 size={16} className="status-icon success" />}
          </div>

          <div className={`agent-item ${activeAgent === 'Reporter' ? 'active' : ''} ${events.some(e => e.text.includes('Reporter') && e.type === 'success') ? 'done' : ''}`}>
            <div className="agent-icon-box">
              <Feather size={20} />
            </div>
            <div className="agent-details">
              <span className="name">Reporter</span>
              <span className="role">Copywriter</span>
            </div>
            {activeAgent === 'Reporter' && <Loader2 size={16} className="status-icon spin" />}
            {events.some(e => e.text.includes('Reporter') && e.type === 'success') && <CheckCircle2 size={16} className="status-icon success" />}
          </div>
        </div>

        <div className="terminal-box">
          <div className="terminal-header">
            <Terminal size={14} />
            <span>System Output</span>
          </div>
          <div className="terminal-body">
            {events.map((e, i) => (
              <div key={i} className={`log-entry ${e.type}`}>
                <span className="time">{new Date().toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' })}</span>
                <span className="msg">{e.text}</span>
              </div>
            ))}
            <div ref={bottomRef} />
          </div>
        </div>
      </aside>

      {/* RIGHT MAIN: CONTENT */}
      <main className="main-content">
        <header className="content-header">
          <div className="breadcrumb">
            <Newspaper size={18} />
            <span>Editorial Preview</span>
          </div>
          <div className="actions">
            <div className="tag">v1.2.0</div>
          </div>
        </header>

        <div className="document-stage">
          {article ? (
            <div className="document-sheet">
              <h1>{topic || "Untitled Draft"}</h1>
              <div className="article-body typing-cursor">
                <ReactMarkdown>{article}</ReactMarkdown>
              </div>
            </div>
          ) : status === 'running' ? (
            <div className="shimmer-wrapper">
              <div className="shimmer-line title"></div>
              <div className="shimmer-line"></div>
              <div className="shimmer-line"></div>
              <div className="shimmer-line short"></div>
              <p className="waiting-text">Waiting for agent input...</p>
            </div>
          ) : (
            <div className="empty-state">
              <div className="pulse-ring"></div>
              <p>Enter a topic to begin...</p>
            </div>
          )}
        </div>
      </main>

    </div>
  )
}

export default App
