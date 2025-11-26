import React, { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import ErrorMessage from '../components/ErrorMessage'
import SuccessMessage from '../components/SuccessMessage'
import LoadingSpinner from '../components/LoadingSpinner'

const Register = () => {
  const [registerData, setRegisterData] = useState({
    nombre: '',
    apellido: '',
    cedula: '',
    telefono: '',
    correo: '',
    password: '',
    confirmPassword: '',
    tipoUsuario: '',
    dependencia: ''
  })
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [loading, setLoading] = useState(false)
  
  const navigate = useNavigate()

  const tiposUsuario = [
    'Personal UC',
    'Familiar SISMEU',
    'Estudiante',
    'Usuario Externo'
  ]

  const dependencias = [
    'FACES',
    'FCS',
    'Comisionaduría de la Rectora',
    'PIPSUC',
    'Secretaría',
    'No aplica'
  ]

  const handleChange = (e) => {
    const { name, value } = e.target
    setRegisterData({
      ...registerData,
      [name]: value
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setSuccess('')
    
    // Validaciones
    if (registerData.password !== registerData.confirmPassword) {
      setError('Las contraseñas no coinciden')
      setLoading(false)
      return
    }
    
    try {
      // Simulación de registro
      const response = {
        data: {
          message: 'Usuario registrado exitosamente'
        }
      }
      
      setSuccess(response.data.message)
      
      // Redirigir al login después de 2 segundos
      setTimeout(() => {
        navigate('/login')
      }, 2000)
      
    } catch (err) {
      setError('Error al registrar usuario')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-2xl w-full mx-auto">
        <div className="text-center mb-8">
          <div className="mx-auto bg-gold w-16 h-16 rounded-full flex items-center justify-center mb-4">
            <svg className="w-8 h-8 text-wine" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z" />
            </svg>
          </div>
          <h2 className="text-3xl font-bold text-wine">Crear Cuenta</h2>
          <p className="mt-2 text-gray-600">Regístrate en SanaUC para reservar consultas médicas</p>
        </div>

        <div className="bg-white shadow-lg rounded-lg p-8">
          {error && <ErrorMessage message={error} onClose={() => setError('')} />}
          {success && <SuccessMessage message={success} onClose={() => setSuccess('')} />}
          
          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Nombre *
                </label>
                <input
                  type="text"
                  name="nombre"
                  required
                  value={registerData.nombre}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="Tu nombre"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Apellido *
                </label>
                <input
                  type="text"
                  name="apellido"
                  required
                  value={registerData.apellido}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="Tu apellido"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Cédula *
                </label>
                <input
                  type="text"
                  name="cedula"
                  required
                  value={registerData.cedula}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="V-12345678"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Teléfono *
                </label>
                <input
                  type="tel"
                  name="telefono"
                  required
                  value={registerData.telefono}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="+58 412 1234567"
                />
              </div>

              <div className="md:col-span-2">
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Correo Electrónico *
                </label>
                <input
                  type="email"
                  name="correo"
                  required
                  value={registerData.correo}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="tu@email.com"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Contraseña *
                </label>
                <input
                  type="password"
                  name="password"
                  required
                  value={registerData.password}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="••••••••"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Confirmar Contraseña *
                </label>
                <input
                  type="password"
                  name="confirmPassword"
                  required
                  value={registerData.confirmPassword}
                  onChange={handleChange}
                  className="input-field w-full"
                  placeholder="••••••••"
                />
              </div>

              <div className="md:col-span-2">
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Tipo de Usuario *
                </label>
                <select
                  name="tipoUsuario"
                  required
                  value={registerData.tipoUsuario}
                  onChange={handleChange}
                  className="input-field w-full"
                >
                  <option value="">Selecciona tu tipo de usuario</option>
                  {tiposUsuario.map((tipo) => (
                    <option key={tipo} value={tipo}>{tipo}</option>
                  ))}
                </select>
              </div>

              {(registerData.tipoUsuario === 'Personal UC' || 
                registerData.tipoUsuario === 'Estudiante' || 
                registerData.tipoUsuario === 'Familiar SISMEU') && (
                <div className="md:col-span-2">
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Dependencia *
                  </label>
                  <select
                    name="dependencia"
                    required
                    value={registerData.dependencia}
                    onChange={handleChange}
                    className="input-field w-full"
                  >
                    <option value="">Selecciona tu dependencia</option>
                    {dependencias.map((dep) => (
                      <option key={dep} value={dep}>{dep}</option>
                    ))}
                  </select>
                </div>
              )}
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full btn-primary py-3 px-4 text-lg font-semibold flex items-center justify-center"
            >
              {loading ? <LoadingSpinner /> : 'Crear Cuenta'}
            </button>
          </form>

          <div className="mt-6 text-center">
            <p className="text-sm text-gray-600">
              ¿Ya tienes cuenta?{' '}
              <Link to="/login" className="font-medium text-gold hover:text-yellow-700">
                Inicia sesión aquí
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Register
