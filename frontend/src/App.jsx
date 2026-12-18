
import './App.css'

const features = [
  { icon: '🗺️', title: 'Smart Routing' },
  { icon: '🛡️', title: 'Risk Analysis' },
  { icon: '📊', title: 'Safety Score' },
]

function App() {
  return (
    <div className="app">
      <header className="navbar">
        <div className="brand">
          <span className="logo">🛡️</span>
          <div>
            <h2>SafeRoute AI</h2>
            <p>Intelligent Safety Navigation</p>
          </div>
        </div>

        <span className="version">
          ● v1.0 Dev
        </span>
      </header>

      <main className="hero">
        <p className="eyebrow">
          SMART MOBILITY • ROAD SAFETY
        </p>

        <h1>
          Your Journey.
          <br />
          <span>Your Safety.</span>
        </h1>

        <p className="description">
          Don't just find the shortest route.
          Find a safer route.
        </p>

        <div className="status">
          ✓ Development Started Successfully
        </div>

        <section className="features">
          {features.map((feature) => (
            <article
              className="feature-card"
              key={feature.title}
            >
              <span>{feature.icon}</span>
              <h3>{feature.title}</h3>
              <p>Coming soon</p>
            </article>
          ))}
        </section>
      </main>

      <footer>
        Developed by Team NaviSentinels
        <br />
        SafeRoute AI — Development Preview
      </footer>
    </div>
  )
}

export default App
