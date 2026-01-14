import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const healthCheck = async () => {
  const response = await api.get('/health');
  return response.data;
};

export const predictClinicalOnly = async (clinicalData) => {
  const response = await api.post('/predict/clinical', clinicalData);
  return response.data;
};

export const predictWithMRI = async (clinicalData, mriImage) => {
  const formData = new FormData();
  formData.append('symptoms', JSON.stringify(clinicalData));
  formData.append('mri_image', mriImage);

  const response = await axios.post(`${API_BASE_URL}/predict`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

export const getModelMetrics = async () => {
  const response = await api.get('/metrics');
  return response.data;
};

export default api;
