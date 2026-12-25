
import React from 'react'

const Footer = () => {
  return (
    <>
      <div
        className="card card-row footer-card d-flex flex-row"
      >

<div className="logo-box">
          <div className="footer-logo">
          <img
          src="/Logo.png"
          className="card-img-start"
          alt="BiteHub"
        />
        <p className="footer-logo-text text-dark fw-bold">Get your favorite food delivered <br/>fast and fresh ,right to your doorstep.</p>
        
        </div>
        <hr />
        <div className="social-icons d-flex justify-content-center gap-4 align-items-center">
        <div className="facebook d-flex justify-content-center align-items-center">
          <a href="https://www.facebook.com/bimal.rijal.752" target="_blank" rel="noopener noreferrer"><i className="bi bi-facebook d-flex justify-content-center align-items-center"></i></a>
        </div>
          <div className="instagram d-flex justify-content-center align-items-center">
          <a href="https://www.instagram.com/bimalrijal_17/" target="_blank" rel="noopener noreferrer"><i className="bi bi-instagram"></i></a>
        </div>
                <div className="twitter d-flex justify-content-center align-items-center">
          <a href="https://twitter.com/bimalrijal_17" target="_blank" rel="noopener noreferrer"><i className="bi bi-twitter"></i></a>
        </div>
         <div className="linkedin d-flex justify-content-center align-items-center">
          <a href="https://www.linkedin.com/in/bimal-rijal-17/" target="_blank" rel="noopener noreferrer"><i className="bi bi-linkedin"></i></a>
        </div>
        </div>
</div>
      

        <div className="card-body">
    <div className="d-flex justify-content-start align-items-center ">
          <i className="bi bi-fork-knife me-2 ms-5 fs-5 quick-links-icon fw-bold"></i>
          <h4 className="card-title">Quick Links</h4>
    </div>

          <div className="quick-links d-flex flex-column ms-5">
          <div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Home</a>
          </div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Restaurants</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Offers</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Track Order</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">About us</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Contact</a>
</div>

          </div>
        </div>

          <div className="card-body">
             <div className="d-flex justify-content-start align-items-center ">
          <i className="bi bi-info-circle-fill me-2 ms-5 fs-5 quick-links-icon fw-bold"></i>
          <h4 className="card-title">Help</h4>
    </div>

          <div className="quick-links d-flex flex-column ms-5">
          <div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">FAQs</a>
          </div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Delivery Info</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Payment Options</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Return & Refund</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-1">Terms & Conditions</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Privacy Policy</a>
</div>

          </div>

        </div>
                  <div className="card-body">
             <div className="d-flex justify-content-start align-items-center ">
          <i className="bi bi-geo-alt-fill  fs-5 me-2 ms-4 quick-links-icon fw-bold"></i>
          <h4 className="card-title">Our Coverage</h4>
    </div>

          <div className="quick-links d-flex flex-column ms-5">
          <div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Kathmandu</a>
          </div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Bhaktapur</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Lalitpur</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">Pokhara</a>
</div>
<div className="link d-flex align-items-center">
                      <span>&gt;</span>
          <a href="/" className="text-decoration-none text-dark fw-bold ms-2">And More...</a>
</div>
<hr />
<div className="across-nepal d-flex align-items-center">
  <i className="bi bi-geo-fill fs-5 geo-icon"></i>
    <p className="fw-bold">Delivering Across <span className="nepal fw-bold">Nepal</span></p> <br />
    
</div>

          </div>

        </div>
      </div>
    </>
  )
}

export default Footer
