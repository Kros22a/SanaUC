import React, { useState, useEffect } from 'react'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
  PointElement,
  LineElement
} from 'chart.js'
import { Bar, Pie, Line } from 'react-chartjs-2'
import ErrorMessage from '../components/ErrorMessage'
import SuccessMessage from '../components/SuccessMessage'
import LoadingSpinner from '../components/LoadingSpinner'

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
  PointElement,
  LineElement
)

const Admin = () => {
  const [stats, setStats] = useState({
    totalConsultas: 1247,
    pacientesActivos: 892,
    ausencias: 45,
    especialidades: [
      { nombre: 'Medicina General', cantidad: 320 },
      { nombre: 'Ginecología', cantidad: 180 },
      { nombre: 'Pediatría', cantidad: 150 },
      { nombre: 'Odontología', cantidad: 120 },
      { nombre: 'Otorrinolaringología', cantidad: 95 },
      { nombre: 'Medicina Interna', cantidad: 85 },
      { nombre: 'Neumonología', cantidad: 75 },
      { nombre: 'Urología', cantidad: 62 }
    ],
    tiposUsuario: [
      { tipo: 'Personal UC', cantidad: 420 },
      { tipo: 'Familiar SISMEU', cantidad: 280 },
      { tipo: 'Estudiante', cantidad: 350 },
      { tipo: 'Externo', cantidad: 197 }
    ],
    asistencia: [
      { mes: 'Ene', asistieron: 180, noAsistieron: 20 },
      { mes: 'Feb', asistieron: 210, noAsistieron: 15 },
      { mes: 'Mar', asistieron: 195, noAsistieron: 25 },
      { mes: 'Abr', asistieron: 220, noAsistieron: 18 }
    ]
  })

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const barData = {
    labels: stats.especialidades.map(e => e.nombre),
    datasets: [
      {
        label: 'Consultas por Especialidad',
        data: stats.especialidades.map(e => e.cantidad),
        backgroundColor: '#B8860B',
        borderColor: '#800020',
        borderWidth: 1,
      },
    ],
  }

  const pieData = {
    labels: stats.tiposUsuario.map(t => t.tipo),
    datasets: [
      {
        data: stats.tiposUsuario.map(t => t.cantidad),
        backgroundColor: [
          '#B8860B',
          '#800020',
          '#006400',
          '#228B22'
        ],
        borderWidth: 1,
      },
    ],
  }

  const lineData = {
    labels: stats.asistencia.map(a => a.mes),
    datasets: [
      {
        label: 'Asistieron',
        data: stats.asistencia.map(a => a.asistieron),
        borderColor: '#006400',
        backgroundColor: 'rgba(0, 100, 0, 0.1)',
        tension: 0.1,
      },
      {
        label: 'No Asistieron',
        data: stats.asistencia.map(a => a.noAsistieron),
        borderColor: '#800020',
        backgroundColor: 'rgba(128, 0, 32, 0.1)',
        tension: 0.1,
      },
    ],
  }

  const options = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
      },
    },
  }

  const handleExport = async () => {
    setLoading(true)
    setError('')
    setSuccess('')
    
    try {
      // Simulación de exportación
      const response = {
        data: {
          message: 'Reporte exportado exitosamente',
          filename: `reporte_sanaUC_${new Date().toISOString().split('T')[0]}.xlsx`
        }
      }
      
      setSuccess(response.data.message)
      
    } catch (err) {
      setError('Error al exportar el reporte')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-wine mb-2">Panel Administrativo</h1>
          <p className="text-gray-600">Estadísticas y gestión del sistema SanaUC</p>
        </div>

        {error && <ErrorMessage message={error} onClose={() => setError('')} />}
        {success && <SuccessMessage message={success} onClose={() => setSuccess('')} />}

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="card">
            <div className="flex items-center">
              <div className="bg-gold p-3 rounded-full mr-4">
                <svg className="w-6 h-6 text-wine" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <div>
                <p className="text-gray-600">Total Consultas</p>
                <p className="text-2xl font-bold text-wine">{stats.totalConsultas}</p>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center">
              <div className="bg-gold p-3 rounded-full mr-4">
                <svg className="w-6 h-6 text-wine" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
                </svg>
              </div>
              <div>
                <p className="text-gray-600">Pacientes Activos</p>
                <p className="text-2xl font-bold text-wine">{stats.pacientesActivos}</p>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center">
              <div className="bg-gold p-3 rounded-full mr-4">
                <svg className="w-6 h-6 text-wine" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L4.082 16.5c-.77.833.192 2.5 1.732 2.5z" />
                </svg>
              </div>
              <div>
                <p className="text-gray-600">Ausencias</p>
                <p className="text-2xl font-bold text-wine">{stats.ausencias}</p>
              </div>
            </div>
          </div>
        </div>

        {/* Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          <div className="card">
            <h3 className="text-xl font-semibold mb-4 text-wine">Consultas por Especialidad</h3>
            <Bar data={barData} options={options} />
          </div>

          <div className="card">
            <h3 className="text-xl font-semibold mb-4 text-wine">Distribución por Tipo de Usuario</h3>
            <Pie data={pieData} options={options} />
          </div>
        </div>

        <div className="card mb-8">
          <h3 className="text-xl font-semibold mb-4 text-wine">Asistencia vs Ausencias</h3>
          <Line data={lineData} options={options} />
        </div>

        {/* Export Button */}
        <div className="text-center">
          <button 
            onClick={handleExport}
            disabled={loading}
            className="btn-success px-6 py-3 text-lg font-semibold flex items-center mx-auto"
          >
            {loading ? (
              <>
                <LoadingSpinner />
                <span className="ml-2">Exportando...</span>
              </>
            ) : (
              <>
                <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
                Exportar Reporte a Excel
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  )
}

export default Admin
