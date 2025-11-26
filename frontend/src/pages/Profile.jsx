import React, { useState, useEffect } from 'react'
import ErrorMessage from '../components/ErrorMessage'
import SuccessMessage from '../components/SuccessMessage'
import LoadingSpinner from '../components/LoadingSpinner'

const Profile = () => {
  const [user, setUser] = useState(null)
  const [reservations, setReservations] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    // Simulación de carga de datos del usuario
    const loadUserData = () => {
      try {
        const userData = {
          id: 1,
          nombre: 'Juan',
          apellido: 'Pérez',
          cedula: 'V-12345678',
          telefono: '+58 412 1234567',
          correo: 'juan.perez@uc.edu.ve',
          tipo_usuario: 'Personal UC',
          dependencia: 'FACES',
          rol: 'usuario',
          created_at: '2024-01-15'
        }
        
        const reservationsData = [
          {
            id: 1,
            especialidad: 'Medicina General',
            fecha: '2024-03-20',
            hora: '09:00',
            estado: 'confirmada'
          },
          {
            id: 2,
            especialidad: 'Odontología',
            fecha: '2024-03-25',
            hora: '14:30',
            estado: 'pendiente'
          }
        ]
        
        setUser(userData)
        setReservations(reservationsData)
      } catch (err) {
        setError('Error al cargar los datos')
      } finally {
        setLoading(false)
      }
    }

    loadUserData()
  }, [])

  const getStatusBadge = (estado) => {
    switch (estado) {
      case 'confirmada':
        return 'badge-success'
      case 'pendiente':
        return 'badge-warning'
      case 'cancelada':
        return 'badge-danger'
      default:
        return 'badge-secondary'
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <LoadingSpinner />
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <ErrorMessage message={error} />
      </div>
    )
  }

  if (!user) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <ErrorMessage message="No se pudieron cargar los datos del usuario" />
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-wine mb-2">Mi Perfil</h1>
          <p className="text-gray-600">Gestiona tu información y consultas médicas</p>
        </div>

        {error && <ErrorMessage message={error} onClose={() => setError('')} />}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Información Personal */}
          <div className="lg:col-span-1">
            <div className="card">
              <h2 className="text-xl font-semibold mb-4 text-wine">Información Personal</h2>
              
              <div className="space-y-4">
                <div>
                  <label className="text-sm text-gray-500">Nombre Completo</label>
                  <p className="font-medium">{user.nombre} {user.apellido}</p>
                </div>
                
                <div>
                  <label className="text-sm text-gray-500">Cédula</label>
                  <p className="font-medium">{user.cedula}</p>
                </div>
                
                <div>
                  <label className="text-sm text-gray-500">Correo Electrónico</label>
                  <p className="font-medium">{user.correo}</p>
                </div>
                
                <div>
                  <label className="text-sm text-gray-500">Teléfono</label>
                  <p className="font-medium">{user.telefono}</p>
                </div>
                
                <div>
                  <label className="text-sm text-gray-500">Tipo de Usuario</label>
                  <p className="font-medium capitalize">{user.tipo_usuario}</p>
                </div>
                
                {user.dependencia && (
                  <div>
                    <label className="text-sm text-gray-500">Dependencia</label>
                    <p className="font-medium">{user.dependencia}</p>
                  </div>
                )}
                
                <div>
                  <label className="text-sm text-gray-500">Rol</label>
                  <p className="font-medium capitalize">{user.rol}</p>
                </div>
                
                <div>
                  <label className="text-sm text-gray-500">Fecha de Registro</label>
                  <p className="font-medium">
                    {new Date(user.created_at).toLocaleDateString('es-VE')}
                  </p>
                </div>
              </div>
              
              <button className="btn-outline mt-6 w-full">
                Editar Perfil
              </button>
            </div>
          </div>

          {/* Reservas */}
          <div className="lg:col-span-2">
            <div className="card">
              <div className="flex justify-between items-center mb-6">
                <h2 className="text-xl font-semibold text-wine">Mis Reservas</h2>
                <button className="btn-primary text-sm">
                  Nueva Reserva
                </button>
              </div>
              
              {reservations.length === 0 ? (
                <div className="text-center py-8">
                  <svg className="w-12 h-12 text-gray-400 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                  </svg>
                  <p className="text-gray-500">No tienes reservas programadas</p>
                  <button className="btn-primary mt-4">
                    Reservar Consulta
                  </button>
                </div>
              ) : (
                <div className="overflow-x-auto">
                  <table className="min-w-full divide-y divide-gray-200">
                    <thead className="bg-gray-50">
                      <tr>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Especialidad
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Fecha y Hora
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Estado
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                          Acciones
                        </th>
                      </tr>
                    </thead>
                    <tbody className="bg-white divide-y divide-gray-200">
                      {reservations.map((reservation) => (
                        <tr key={reservation.id} className="hover:bg-gray-50">
                          <td className="px-6 py-4 whitespace-nowrap">
                            <div className="text-sm font-medium text-gray-900">
                              {reservation.especialidad}
                            </div>
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap">
                            <div className="text-sm text-gray-900">
                              {new Date(reservation.fecha).toLocaleDateString('es-VE')}
                            </div>
                            <div className="text-sm text-gray-500">
                              {reservation.hora}
                            </div>
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap">
                            <span className={`badge ${getStatusBadge(reservation.estado)}`}>
                              {reservation.estado}
                            </span>
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                            <button className="text-gold hover:text-yellow-700 mr-3">
                              Ver
                            </button>
                            {reservation.estado === 'pendiente' && (
                              <button className="text-red-600 hover:text-red-900">
                                Cancelar
                              </button>
                            )}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Profile
