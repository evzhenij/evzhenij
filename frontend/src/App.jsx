import { useState } from 'react'

export default function App() {
  const [password, setPassword] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const checkPassword = async () => {
    if (!password) return
    setLoading(true)
    
    try {
      const res = await fetch('http://localhost:8000/api/password/check', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ password })
      })
      const data = await res.json()
      setResult(data)
    } catch (e) {
      console.error(e)
    } finally {
      setLoading(false)
    }
  }

  const colors = ['red', 'orange', 'gold', 'yellowgreen', 'green']
  const labels = ['Очень слабый', 'Слабый', 'Средний', 'Надежный', 'Отличный']
  
  // Более человечные и короткие комментарии
  const comments = [
    'Слишком просто. Взломают в два счета.',
    'Слабовато. Придумай что-нибудь понадежнее.',
    'Уже лучше, но до идеала далеко.',
    'Хороший пароль, но можно и покруче.',
    'Отличный пароль, такой так просто не подберешь.'
  ]
  
  const score = result?.score ?? 0
  const currentColor = colors[score]
  const currentLabel = labels[score]
  const currentComment = comments[score]

  return (
    <div style={{ maxWidth: 500, margin: '50px auto', color: 'white', padding: '0 20px', fontFamily: 'sans-serif' }}>
      <h1 style={{ textAlign: 'center', marginBottom: 30 }}>Проверка пароля</h1>
      
      <div style={{ display: 'flex', gap: 10 }}>
        <input 
          type="text" 
          value={password} 
          onChange={e => setPassword(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && checkPassword()}
          placeholder="Введите пароль..."
          style={{ flex: 1, padding: 12, borderRadius: 6, border: '1px solid gray', background: 'black', color: 'white' }}
        />
        <button 
          onClick={checkPassword} 
          disabled={loading}
          style={{ padding: '0 20px', borderRadius: 6, border: 'none', background: 'royalblue', color: 'white', cursor: 'pointer' }}
        >
          {loading ? '...' : 'Проверить'}
        </button>
      </div>

      {result && (
        <div style={{ marginTop: 20, padding: 20, background: 'black', borderRadius: 8, border: '1px solid gray' }}>

          {/* Блок с результатом утечки */}
            {result.pwned_count > 0 && (
              <div style={{ background: 'darkred', padding: 10, borderRadius: 6, marginBottom: 15, textAlign: 'center', fontWeight: 'bold' }}>
              {result.pwned_count === 999999 
              ? 'Этот пароль найден в локальной базе утечек (MSSQL)!' 
              : `Этот пароль был скомпрометирован ${result.pwned_count} раз!`}
              </div>

          )}
          
          <div style={{ marginBottom: 15 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 14, marginBottom: 5 }}>
              <span style={{ color: 'lightgray' }}>Надежность:</span>
              <span style={{ color: currentColor, fontWeight: 'bold' }}>{currentLabel} ({score}/4)</span>
            </div>
            
            <div style={{ height: 8, background: 'dimgray', borderRadius: 4, overflow: 'hidden', marginBottom: 10 }}>
              <div style={{ 
                width: `${(score / 4) * 100}%`, 
                height: '100%', 
                background: currentColor, 
                transition: '0.3s' 
              }} />
            </div>

            <div style={{ color: currentColor, fontStyle: 'italic', fontSize: 14 }}>
              {currentComment}
            </div>
          </div>

          {result.warning && (
            <div style={{ color: 'gold', marginBottom: 10, fontSize: 14 }}>
              {result.warning}
            </div>
          )}

          {result.suggestions?.length > 0 && (
            <div style={{ borderTop: '1px solid gray', paddingTop: 10 }}>
              <div style={{ fontSize: 14, fontWeight: 'bold', marginBottom: 5, color: 'silver' }}>Рекомендации:</div>
              <ul style={{ margin: 0, paddingLeft: 20, color: 'lightgray', fontSize: 14 }}>
                {result.suggestions.map((s, i) => <li key={i}>{s}</li>)}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  )
}