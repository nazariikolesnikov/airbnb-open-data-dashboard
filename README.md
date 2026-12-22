## Overview

**Airbnb Open Data Dashboard** is an interactive analytics web application built with Django. It visualizes Airbnb listing data through clear, responsive charts and KPI cards, helping users explore average prices by room type, listing distribution, price ranges, cancellation policies, and the most active neighbourhoods. The dashboard also includes dynamic sliders that update the total number of listings and the related charts in real time.

The project is designed as a practical full-stack Django example: it uses PostgreSQL for data storage, Chart.js for frontend visualizations, and Gunicorn for production serving on Render.

###  Airbnb_Open_Data.csv (Google Drive): 

https://drive.google.com/file/d/1Z0rYWQ4RENtcdSXoH1BpR1mJ43ylfXQQ/view?usp=sharing

#### 🚀 Live Demo: [Link](https://airbnb-open-data-dashboard.onrender.com)

<img width="2047" height="907" alt="Medical Insurance Cost Estimator Chart Image" src="https://github.com/nazariikolesnikov/airbnb-open-data-dashboard/blob/main/airbnb-open-data-dashboard-overviews.png" /><br/>

## Features

- Interactive KPI cards for key Airbnb metrics
- Average price comparison by room type
- Doughnut chart showing room-type distribution
- Price histogram for listing distribution
- Polar area chart for cancellation policies
- Top 5 neighbourhoods by number of published listings
- Dynamic sliders under **Total Listings** for room types and neighbourhoods
- Real-time chart updates when sliders are adjusted
- Responsive dashboard layout for desktop and mobile
- Animated background and clean Airbnb-inspired UI
- Deployed on Render with PostgreSQL

## Tech Stack

**Backend**
- Django 6.1.4
- Django REST Framework 3.18.3
- PostgreSQL
- `psycopg2-binary`
- `dj-database-url`
- `python-dotenv`
- Gunicorn

**Frontend**
- HTML5
- CSS3
- JavaScript
- Chart.js

**Deployment**
- Render
- Gunicorn
- `build.sh`
- `requirements.txt`

---

## Deployment

The project is configured for deployment on **Render**.

### Build Command

```bash
chmod a+x build.sh && ./build.sh
```

### Start Command

```bash
gunicorn airbnb_open_data_project.wsgi:application --bind 0.0.0.0:$PORT
```

### Environment Variables

Set the following variables in the Render dashboard:

```env
PYTHON_VERSION=3.12.11
DATABASE_URL=your_postgresql_database_url
SECRET_KEY=your_django_secret_key
DEBUG=False
ALLOWED_HOSTS=your-render-domain
```

### Important Notes

- `gunicorn` must be listed in `requirements.txt`.
- Run `python manage.py collectstatic` during the build.
- Run `python manage.py migrate` during the build or release step.
- After changing dependencies, use **Manual Deploy → Clear build cache & deploy**.



