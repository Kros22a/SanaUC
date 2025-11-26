import React from 'react'

const Footer = () => {
  return (
    <footer className="bg-dark-green text-white py-8">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div>
            <h3 className="text-xl font-bold mb-4">SanaUC</h3>
            <p className="text-gray-300">
              Sistema de gestión de consultas médicas para la comunidad universitaria.
            </p>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4">Enlaces rápidos</h4>
            <ul className="space-y-2">
              <li><a href="#" className="text-gray-300 hover:text-gold transition duration-300">Reservar consulta</a></li>
              <li><a href="#" className="text-gray-300 hover:text-gold transition duration-300">Panel administrativo</a></li>
              <li><a href="#" className="text-gray-300 hover:text-gold transition duration-300">Contacto</a></li>
            </ul>
          </div>
          
          <div>
            <h4 className="font-semibold mb-4">Contacto</h4>
            <address className="text-gray-300 not-italic">
              <p>Universidad Central</p>
              <p>Tel: (0212) 123-4567</p>
              <p>Email: info@sanauc.edu.ve</p>
            </address>
          </div>
        </div>
        
        <div className="border-t border-gray-700 mt-8 pt-6 text-center text-gray-400">
          <p>&copy; 2024 SanaUC. Todos los derechos reservados.</p>
        </div>
      </div>
    </footer>
  )
}

export default Footer
