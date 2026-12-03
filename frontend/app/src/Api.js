import axios from 'axios';

const API = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Attach JWT token automatically
API.interceptors.request.use(
  (config) => {
    const userInfo = localStorage.getItem('userInfo');

    if (userInfo) {
      const user = JSON.parse(userInfo);

      if (user.access) {
        config.headers.Authorization = `Bearer ${user.access}`;
      }
    }

    return config;
  },
  (error) => Promise.reject(error)
);

export default API;
