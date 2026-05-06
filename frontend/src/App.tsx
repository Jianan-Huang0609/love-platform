import { useState } from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'

const PIN_KEY = 'love_pin_user'

function Home() {
  return (
    <div style={{ padding: 40, textAlign: 'center', fontFamily: 'system-ui' }}>
      <h1>Love Platform</h1>
      <p style={{ color: '#888' }}>两个人的私有空间</p>
      <div style={{ display: 'flex', gap: 16, justifyContent: 'center', marginTop: 32 }}>
        <Link to="/spinner" style={btnStyle}>转盘</Link>
        <Link to="/goals" style={btnStyle}>人生指标</Link>
        <Link to="/meetings" style={btnStyle}>开会</Link>
        <Link to="/dates" style={btnStyle}>约会</Link>
        <Link to="/anniversaries" style={btnStyle}>纪念日</Link>
      </div>
    </div>
  )
}

function Spinner() {
  return (
    <div style={{ padding: 20 }}>
      <Link to="/" style={{ color: '#d97706' }}>← 返回</Link>
      <iframe
        src="https://hjn-bot.github.io/Love-Spinner/"
        style={{ width: '100%', height: 'calc(100vh - 60px)', border: 'none', marginTop: 12 }}
        title="Love Spinner"
      />
    </div>
  )
}

function Goals() {
  return <Placeholder title="人生方向指标" />
}

function Meetings() {
  return <Placeholder title="开会记录" />
}

function Dates() {
  return <Placeholder title="约会记录" />
}

function Anniversaries() {
  return <Placeholder title="纪念日" />
}

function Placeholder({ title }: { title: string }) {
  return (
    <div style={{ padding: 40, textAlign: 'center' }}>
      <Link to="/" style={{ color: '#d97706' }}>← 返回</Link>
      <h2 style={{ marginTop: 40 }}>{title}</h2>
      <p style={{ color: '#888' }}>Coming soon</p>
    </div>
  )
}

const btnStyle: React.CSSProperties = {
  padding: '12px 24px',
  background: '#faf9f5',
  border: '1px solid #e8e6de',
  borderRadius: 8,
  textDecoration: 'none',
  color: '#141413',
  fontWeight: 600,
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/spinner" element={<Spinner />} />
        <Route path="/goals" element={<Goals />} />
        <Route path="/meetings" element={<Meetings />} />
        <Route path="/dates" element={<Dates />} />
        <Route path="/anniversaries" element={<Anniversaries />} />
      </Routes>
    </BrowserRouter>
  )
}
