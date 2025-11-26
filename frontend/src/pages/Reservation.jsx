import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import ErrorMessage from '../components/ErrorMessage'
import SuccessMessage from '../components/SuccessMessage'
import LoadingSpinner from '../components/LoadingSpinner'

const Reservation = () => {
  const [formData, setFormData] = useState({
    nombre: '',
    apellido: '',
    cedula: '',
    telefono: '',
    correo: '',
    especialidad: '',
    tipoUsuario: '',
    dependencia: '',
    fecha: '',
    hora: ''
  })

  const [step, setStep] = useState(1)
  const [availableDates, setAvailableDates] = useState([])
  const [availableTimes, setAvailableTimes] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const navigate = useNavigate()

  const especialidades = [
    'Medicina General',
    'Ginecología',
    'Medicina Interna',
    'Pediatría',
    'Odontología',
    'Otorrinolaringología',
    'Neumonología',
    'Urología'
  ]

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

  // Horarios disponibles (simulación)
  const horariosDisponibles = [
    '08:00', '08:30', '09:00', '09:30', '10:00', '10:30',
    '11:00', '11:30', '12:00', '12:30', '13:00', '13:30',
    '14:00', '14:30', '15:00', '15:30', '16:00', '16:30'
  ]

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData({
      ...formData,
      [name]: value
    })

    // Si cambia la especialidad, obtener fechas disponibles
    if (name === 'especialidad') {
      // Simulación de fechas disponibles
      const dates = []
      const today = new Date()
      for (let i = 1; i <= 14; i++) {
        const date = new Date(today)
        date.setDate(today.getDate() + i)
        // Excluir fines de semana
        if (date.getDay() !== 0 && date.getDay() !== 6) {
          dates.push(date.toISOString().split('T')[0])
        }
      }
      setAvailableDates(dates)
    }

    // Si cambia la fecha, obtener horarios disponibles
    if (name === 'fecha') {
      setAvailableTimes(horariosDisponibles)
    }
  }

  const nextStep = () => {
    if (step < 4) setStep(step + 1)
  }

  const prevStep = () => {
    if (step > 1) setStep(step - 1)
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setSuccess('')
    
    try {
      // Simulación de reserva
      const response = {
        data: {
          message: 'Reserva realizada con éxito',
          reservationId: Math.floor(Math.random() * 10000)
        }
      }
      
      setSuccess(response.data.message)
      
      // Redirigir al perfil después de 2 segundos
      setTimeout(() => {
        navigate('/perfil')
      }, 2000)
      
    } catch (err) {
      setError('Error al realizar la reserva')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-wine mb-2">Reservar Consulta Médica</h1>
          <p className="text-gray-600">Completa el formulario para agendar tu cita</p>
        </div>

        {/* Progress Bar */}
        <div className="mb-8">
          <div className="flex justify-between relative">
            <div className="absolute top-1/2 left-0 right-0 h-1 bg-gray-200 -translate-y-1/2"></div>
            <div 
              className="absolute top-1/2 left-0 h-1 bg-gold -translate-y-1/2 transition-all duration-300"
              style={{ width: `${(step / 4) * 100}%` }}
            ></div>
            
            {[1, 2, 3, 4].map((num) => (
              <div key={num} className="relative z-10">
                <div className={`w-8 h-8 rounded-full flex items-center justify-center ${
                  step >= num ? 'bg-gold text-white' : 'bg-gray-200 text-gray-500'
                }`}>
                  {num}
                </div>
                <div className="text-xs mt-2 text-center">
                  {num === 1 && 'Datos'}
                  {num === 2 && 'Tipo'}
                  {num === 3 && 'Fecha'}
                  {num === 4 && 'Hora'}
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white shadow-lg rounded-lg p-8">
          {error && <ErrorMessage message={error} onClose={() => setError('')} />}
          {success && <SuccessMessage message={success} onClose={() => setSuccess('')} />}
          
          <form onSubmit={handleSubmit}>
            {/* Step 1: Datos Personales */}
            {step === 1 && (
              <div className="space-y-6 slide-up">
                <h2 className="text-2xl font-bold text-wine mb-6">Datos Personales</h2>
                
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Nombre *
                    </label>
                    <input
                      type="text"
                      name="nombre"
                      required
                      value={formData.nombre}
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
                      value={formData.apellido}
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
                      value={formData.cedula}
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
                      value={formData.telefono}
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
                      value={formData.correo}
                      onChange={handleChange}
                      className="input-field w-full"
                      placeholder="tu@email.com"
                    />
                  </div>

                  <div className="md:col-span-2">
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Especialidad Médica *
                    </label>
                    <select
                      name="especialidad"
                      required
                      value={formData.especialidad}
                      onChange={handleChange}
                      className="input-field w-full"
                    >
                      <option value="">Selecciona una especialidad</option>
                      {especialidades.map((esp) => (
                        <option key={esp} value={esp}>{esp}</option>
                      ))}
                    </select>
                  </div>
                </div>
              </div>
            )}

            {/* Step 2: Tipo de Usuario */}
            {step === 2 && (
              <div className="space-y-6 slide-up">
                <h2 className="text-2xl font-bold text-wine mb-6">Tipo de Usuario</h2>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Tipo de Usuario *
                  </label>
                  <select
                    name="tipoUsuario"
                    required
                    value={formData.tipoUsuario}
                    onChange={handleChange}
                    className="input-field w-full"
                  >
                    <option value="">Selecciona tu tipo de usuario</option>
                    {tiposUsuario.map((tipo) => (
                      <option key={tipo} value={tipo}>{tipo}</option>
                    ))}
                  </select>
                </div>

                {(formData.tipoUsuario === 'Personal UC' || 
                  formData.tipoUsuario === 'Estudiante' || 
                  formData.tipoUsuario === 'Familiar SISMEU') && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      Dependencia *
                    </label>
                    <select
                      name="dependencia"
                      required
                      value={formData.dependencia}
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
            )}

            {/* Step 3: Fecha de Reserva */}
            {step === 3 && (
              <div className="space-y-6 slide-up">
                <h2 className="text-2xl font-bold text-wine mb-6">Seleccionar Fecha</h2>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Fecha de Reserva *
                  </label>
                  <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
                    {availableDates.map((date) => (
                      <button
                        key={date}
                        type="button"
                        onClick={() => {
                          setFormData({...formData, fecha: date})
                          nextStep()
                        }}
                        className={`p-3 rounded-lg border-2 text-center transition duration-300 ${
                          formData.fecha === date 
                            ? 'border-gold bg-gold text-white' 
                            : 'border-gray-200 hover:border-gold hover:bg-yellow-50'
                        }`}
                      >
                        {new Date(date).toLocaleDateString('es-VE', {
                          weekday: 'short',
                          day: 'numeric',
                          month: 'short'
                        })}
                      </button>
                    ))}
                  </div>
                </div>

                {formData.fecha && (
                  <div className="bg-green-50 border border-green-200 rounded-lg p-4">
                    <div className="flex items-center">
                      <svg className="w-5 h-5 text-green-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                      </svg>
                      <span className="text-green-800 font-medium">
                        Fecha seleccionada: {new Date(formData.fecha).toLocaleDateString('es-VE')}
                      </span>
                    </div>
                  </div>
                )}
              </div>
            )}

            {/* Step 4: Hora de Reserva */}
            {step === 4 && (
              <div className="space-y-6 slide-up">
                <h2 className="text-2xl font-bold text-wine mb-6">Seleccionar Hora</h2>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Hora de Reserva *
                  </label>
                  <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-6 gap-2">
                    {availableTimes.map((time) => (
                      <button
                        key={time}
                        type="button"
                        onClick={() => setFormData({...formData, hora: time})}
                        className={`p-2 rounded-lg border-2 text-center transition duration-300 ${
                          formData.hora === time 
                            ? 'border-gold bg-gold text-white' 
                            : 'border-gray-200 hover:border-gold hover:bg-yellow-50'
                        }`}
                      >
                        {time}
                      </button>
                    ))}
                  </div>
                </div>

                {formData.hora && (
                  <div className="bg-green-50 border border-green-200 rounded-lg p-4">
                    <div className="flex items-center">
                      <svg className="w-5 h-5 text-green-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                      </svg>
                      <span className="text-green-800 font-medium">
                        Hora seleccionada: {formData.hora}
                      </span>
                    </div>
                  </div>
                )}

                <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                  <div className="flex items-center">
                    <svg className="w-5 h-5 text-blue-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    <div>
                      <p className="text-blue-800 font-medium">Resumen de tu reserva:</p>
                      <p className="text-blue-700 text-sm">
                        {formData.especialidad} - {new Date(formData.fecha).toLocaleDateString('es-VE')} a las {formData.hora}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Navigation Buttons */}
            <div className="flex justify-between mt-8">
              <button
                type="button"
                onClick={prevStep}
                disabled={step === 1}
                className={`px-6 py-2 rounded-lg font-medium ${
                  step === 1 
                    ? 'bg-gray-200 text-gray-500 cursor-not-allowed' 
                    : 'bg-gray-300 text-gray-700 hover:bg-gray-400'
                }`}
              >
                Anterior
              </button>

              {step < 4 ? (
                <button
                  type="button"
                  onClick={nextStep}
                  disabled={!formData.fecha && step === 3}
                  className={`px-6 py-2 rounded-lg font-medium ${
                    (!formData.fecha && step === 3)
                      ? 'bg-gray-200 text-gray-500 cursor-not-allowed'
                      : 'btn-primary'
                  }`}
                >
                  Siguiente
                </button>
              ) : (
                <button
                  type="submit"
                  disabled={!formData.hora || loading}
                  className={`px-6 py-2 rounded-lg font-medium flex items-center ${
                    formData.hora && !loading
                      ? 'btn-success' 
                      : 'bg-gray-200 text-gray-500 cursor-not-allowed'
                  }`}
                >
                  {loading ? <LoadingSpinner /> : 'Confirmar Reserva'}
                </button>
              )}
            </div>
          </form>
        </div>
      </div>
    </div>
  )
}

export default Reservation
