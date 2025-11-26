import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'

const Header = () => {
  const { user, logout, isAuthenticated } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/')
  }

  return (
    <header className="bg-wine text-white shadow-lg">
      <div className="container mx-auto px-4 py-4 flex justify-between items-center">
        <Link to="/" className="flex items-center space-x-2">
          <div className="bg-gold w-10 h-10 rounded-full flex items-center justify-center">
            <span className="text-wine font-bold text-xl">S</span>
          </div>
          <span className="text-xl font-bold">SanaUC</span>
        </Link>
        
        <nav className="hidden md:flex space-x-6">
          <Link to="/" className="hover:text-gold transition duration-300">Inicio</Link>
          <Link to="/reservar" className="hover:text-gold transition duration-300">Reservar</Link>
          
          {isAuthenticated ? (
            <>
              <Link to="/perfil" className="hover:text-gold transition duration-300">Mi Perfil</Link>
              {user?.role === 'admin' && (
                <Link to="/admin" className="hover:text-gold transition duration-300">Admin</Link>
              )}
              <button 
                onClick={handleLogout}
                className="hover:text-gold transition duration-300"
              >
                Cerrar Sesión
              </button>
            </>
          ) : (
            <Link to="/login" className="hover:text-gold transition duration-300">Ingresar</Link>
          )}
        </nav>
        
        <div className="md:hidden">
          <button className="text-white">
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
            </svg>
          </button>
        </div>
      </div>
    </header>
  )
}

export default Header
