import { useState } from 'react'
import Header from './components/Header'
import BackendList from './components/BackendList'
import JobList from './components/JobList'

function App() {
  const [activeTab, setActiveTab] = useState<'backends' | 'jobs'>('backends')

  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      
      <main className="container mx-auto px-4 py-8">
        <div className="mb-6 border-b border-gray-200">
          <nav className="-mb-px flex space-x-8">
            <button
              onClick={() => setActiveTab('backends')}
              className={`${activeTab === 'backends' 
                ? 'border-indigo-500 text-indigo-600' 
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'} 
                whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm`}
            >
              Quantum Backends
            </button>
            <button
              onClick={() => setActiveTab('jobs')}
              className={`${activeTab === 'jobs' 
                ? 'border-indigo-500 text-indigo-600' 
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'} 
                whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm`}
            >
              Quantum Jobs
            </button>
          </nav>
        </div>

        <div className="mt-6">
          {activeTab === 'backends' ? <BackendList /> : <JobList />}
        </div>
      </main>

      <footer className="bg-white shadow-inner py-4 mt-8">
        <div className="container mx-auto px-4 text-center text-gray-500 text-sm">
          IBM Quantum Dashboard - Powered by Qiskit
        </div>
      </footer>
    </div>
  )
}

export default App