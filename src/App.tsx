import { Navbar } from './components/Navbar'
import { Hero } from './components/Hero'
import { CompanyOverview } from './components/CompanyOverview'
import { Careers } from './components/Careers'

export default function App() {
  return (
    <div className="relative min-h-screen overflow-x-hidden bg-black text-white">
      <Navbar />
      <main>
        <Hero />
        <CompanyOverview />
        <Careers />
      </main>
    </div>
  )
}
