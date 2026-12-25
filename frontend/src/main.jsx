import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import 'bootstrap/dist/css/bootstrap.min.css'
import 'bootstrap/dist/js/bootstrap.bundle.min.js'
import './index.css'
import App from './App.jsx'
import './assets/style.css'
import My_route from './My_route.jsx'
import './Base.jsx'

createRoot(document.getElementById('root')).render(
  <>
    <My_route />
  </>,
)
