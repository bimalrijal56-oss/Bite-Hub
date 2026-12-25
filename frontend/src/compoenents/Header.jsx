import React from 'react' 
import { useLocation } from 'react-router-dom';

const Header = () => {
  let location = useLocation();
  return (
    <header className="main-header">

      <nav className="navbar navbar-expand-md bg-1">
        <div className="container-fluid">

          <a href='/' className="logo-head me-2">
            <img
              src="/Logo.png"
              alt="Bite Hub"
              loading="lazy"
            />
          </a>

          <button
            className="btn-icon navbar-toggler"
            type="button"
            data-bs-toggle="collapse"
            data-bs-target="#navbarContent"
            aria-controls="navbarContent"
            aria-expanded="false"
            aria-label="Toggle navigation"
          >
            <span className="navbar-toggler-icon"></span>
          </button>

          <div className="collapse navbar-collapse" id="navbarContent">

            <ul className="navbar-nav mx-auto">

              <li className={`nav-item d-flex align-items-center${location.pathname === '/' ? ' active' : ''}`}>
                <i className="bi bi-house-door-fill fs-5"></i>
                <a className="nav-link" href="/">Home</a>
              </li>

              <li className={`nav-item d-flex align-items-center${location.pathname === '/restaurants' ? ' active' : ''}`}>
                <i className="bi bi-fork-knife fs-5"></i>
                <a className="nav-link" href="/restaurants">Restaurants</a>
              </li>

              <li className={`nav-item d-flex align-items-center${location.pathname === '/offers' ? ' active' : ''}`}>
                <i className="bi bi-tag-fill fs-5"></i>
                <a className="nav-link" href="/offers">Offers</a>
              </li>

              <li className={`nav-item d-flex align-items-center${location.pathname === '/track-order' ? ' active' : ''}`}>
                <i className="bi bi-box2-fill fs-5"></i>
                <a className="nav-link" href="/track-order">Track Order</a>
              </li>

              <li className={`nav-item d-flex align-items-center${location.pathname === '/about' ? ' active' : ''}`}>
                <i className="bi bi-info-circle-fill fs-5"></i>
                <a className="nav-link" href="/about">About</a>
              </li>

              <li className={`nav-item d-flex align-items-center${location.pathname === '/contact' ? ' active' : ''}`}>
                <i className="bi bi-envelope-fill fs-5"></i>
                <a className="nav-link" href="/contact">Contact</a>
              </li>

            </ul>

            <form className="hstack gap-2" role="search">
              <input
                className="search-box form-control rounded-pill"
                type="search"
                placeholder="Search for food..."
                aria-label="Search"
              />

              <button
                className="btn-solid btn-icon border-0"
                type="submit"
              >
                <i className="bi bi-search"></i>
              </button>
            </form>

            <div className="header-actions hstack gap-3">

          <a className="nav-item d-flex m-2">
          <i className="bi bi-cart-fill fs-5"></i>
            
          </a>
            <a className="account-info d-flex m-2 justify-content-center">
            <i className="bi bi-person-fill fs-5"></i>
            
          </a>



            </div>

          </div>
        </div>
      </nav>

    </header>
  )
}

export default Header