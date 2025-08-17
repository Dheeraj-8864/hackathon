import React from 'react'

const Header: React.FC = () => {
  return (
    <header className="bg-white shadow">
      <div className="container mx-auto px-4 py-6 flex items-center">
        <img src="/quantum.svg" alt="Quantum Logo" className="h-10 w-10 mr-3" />
        <div>
          <h1 className="text-2xl font-bold text-gray-900">IBM Quantum Dashboard</h1>
          <p className="text-sm text-gray-500">Monitor quantum backends and jobs in real-time</p>
        </div>
      </div>
    </header>
  )
}

export default Header