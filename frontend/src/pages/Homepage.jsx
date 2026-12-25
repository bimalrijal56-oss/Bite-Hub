import React, { useEffect, useState } from 'react'
import axios from 'axios';

const Homepage = () => {
 const [restaurants,setRestaurants] = useState([]);
useEffect(()=>{
  axios.get('http://127.0.0.1:8000/api/restaurant?format=json')
    .then((response)=>{
      setRestaurants(response.data);

  })
  .catch((error)=>{
    console.log(error);
  })
},[])
  return (
    <>
    <div id="carouselExampleIndicators" className="carousel slide" data-bs-ride="carousel">
  <div className="carousel-indicators">
    <button type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide-to="0" className="active" aria-current="true" aria-label="Slide 1"></button>
    <button type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide-to="1" aria-label="Slide 2"></button>
    <button type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide-to="2" aria-label="Slide 3"></button>
  </div>
  <div className="carousel-inner">
    <div className="carousel-item active">
      <img className="d-block w-100" src="/slide1.png" alt="First slide"/>
    </div>
    <div className="carousel-item">
      <img className="d-block w-100" src="/slide2.png" alt="Second slide"/>
    </div>
    <div className="carousel-item">
      <img className="d-block w-100" src="/slide3.png" alt="Third slide"/>
    </div>
  </div>
  <button className="carousel-control-prev" type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide="prev">
    <span className="carousel-control-prev-icon" aria-hidden="true"></span>
    <span className="visually-hidden">Previous</span>
  </button>
  <button className="carousel-control-next" type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide="next">
    <span className="carousel-control-next-icon" aria-hidden="true"></span>
    <span className="visually-hidden">Next</span>
  </button>
</div>


  <div className="food-list col-md-10 d-flex justify-content-between align-items-center flex-wrap m-5">
    <div className="food-box">
          <div className="food pizza-box">
    <img src="/pizza-icon.png" alt="Pizza" loading= "lazy" />
    </div>
    <p className="food-text mt-1">Pizza</p>
    </div>
    <div className="food-box">
          <div className="food burger-box">
      <img src="/burger-icon.png" alt="Burger" loading= "lazy" />
    </div>
    <p className="food-text mt-1">Burger</p>
    </div>
 <div className="food-box">
      <div className="food chinese-box">
<img src="/noodle-icon.png" alt="Noodles" loading= "lazy" />
    </div>
    <p className="food-text mt-1">Chinese</p>
 </div>
    <div className="food-box">
          <div className="food momo-box">
<img src="/momo-icon.png" alt="Momo" loading= "lazy" />
    </div>
    <p className="food-text mt-1">Momo</p>
    </div>
    <div className="food-box">
          <div className="food drink-box">
<img src="/colddrink-icon.png" alt="Cold Drink" loading= "lazy" />
    </div>
    <p className="food-text mt-1">Drinks</p>
    </div>

    <div className="food-box">
    <div className="food chicken-box">
<img src="/legpiece-icon.png" alt="Chicken" loading= "lazy" />
    </div>
    <p className="food-text mt-1">Chicken</p>
    </div>

    <div className="food-box">
      <div className="food dessert-box">
        <img src="/cake-icon.png" alt="Cake" loading= "lazy" />
      </div>
      <p className="food-text mt-1">Dessert</p>
    </div>

<div className="food-box">
      <div className="food moreitems-box">
    <i className="bi bi-grid-fill fs-4 mt-3 more-icon"></i>
    </div>
    <p className="food-text mt-1">More</p>
</div>


  </div>


  <div className="restaurant-list">
    {restaurants.map((item) => (
      <article className="restaurant-card" key={item.id}>
        <div className="restaurant-banner">
          <img src={item.banner} alt="Restaurant Food" />
          <span className="restaurant-tag">
            <p className="fw-bold">{item.tag}</p>
          </span>
          <button className="favorite-btn" aria-label="Add to favorites">
            <i className="bi bi-heart"></i>
          </button>
        </div>

        <div className="restaurant-details">
          <div className="restaurant-logo">
            <img src={item.logo} alt={item.name} />
          </div>
          <div className="restaurant-info">
            <h3 className="restaurant-name">{item.name}</h3>
            <p className="restaurant-description">
              {item.description.slice(0, 50)}...
            </p>
            <div className="restaurant-meta">
              <span className="delivery-time">
                <i className="bi bi-clock"></i>
                {item.opening_time} - {item.closing_time}
              </span>
              <span className="delivery-fee">
                <i className="bi bi-truck"></i>
                {item.delivery_fee}
              </span>
            </div>
          </div>
        </div>
      </article>
    ))}
  </div>
    </>
  )
}

export default Homepage
