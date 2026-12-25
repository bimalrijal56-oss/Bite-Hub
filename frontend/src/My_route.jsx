import React from 'react'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import Base from './Base'
import Homepage from './pages/Homepage'

const My_route = () => {
  return (
    <>
    <BrowserRouter>
    <Routes >
    <Route path = '/' element = {<Base />}>   
    <Route index element = {<Homepage />} />  




    </Route>
    </Routes>
    </BrowserRouter>
      
    </>
  )
}

export default My_route
