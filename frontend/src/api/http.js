import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:5000",
});

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("authToken");
    if (token) {
      config.headers["Authentication-Token"] = token;
    }
    config.headers["Content-Type"] = "application/json";
    return config;
  },
  (error) => Promise.reject(error)
);

export default api;
