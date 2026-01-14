import React, { useState } from 'react';
import Home from './components/Home';
import SymptomForm from './components/SymptomForm';
import MRIUpload from './components/MRIUpload';
import PredictionDashboard from './components/PredictionDashboard';
import { predictClinicalOnly, predictWithMRI } from './services/api';
import './App.css';

function App() {
  const [currentPage, setCurrentPage] = useState('home');
  const [clinicalData, setClinicalData] = useState(null);
  const [predictionResult, setPredictionResult] = useState(null);
  const [error, setError] = useState(null);

  const handleSymptomSubmit = (data) => {
    setClinicalData(data);
    setCurrentPage('mri-upload');
  };

  const handlePrediction = async (clinical, mriImage) => {
    try {
      setError(null);
      
      let response;
      if (mriImage) {
        // Prediction with MRI
        response = await predictWithMRI(clinical, mriImage);
      } else {
        // Clinical-only prediction
        response = await predictClinicalOnly(clinical);
      }

      if (response.success) {
        setPredictionResult(response.prediction);
        setCurrentPage('results');
      } else {
        throw new Error('Prediction failed');
      }
    } catch (err) {
      console.error('Prediction error:', err);
      setError(err.response?.data?.detail || err.message || 'Prediction failed. Please try again.');
      throw err;
    }
  };

  const handleReset = () => {
    setCurrentPage('home');
    setClinicalData(null);
    setPredictionResult(null);
    setError(null);
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1 className="app-title" onClick={handleReset} style={{ cursor: 'pointer' }}>
            🧠 PAM Prediction System
          </h1>
          <p className="app-tagline">AI-Powered Early Detection</p>
        </div>
      </header>

      <main className="app-main">
        {error && (
          <div className="error-banner">
            <span className="error-icon">⚠️</span>
            <span>{error}</span>
            <button className="error-close" onClick={() => setError(null)}>✕</button>
          </div>
        )}

        {currentPage === 'home' && (
          <Home onNavigate={setCurrentPage} />
        )}

        {currentPage === 'symptoms' && (
          <SymptomForm 
            onSubmit={handleSymptomSubmit}
            onNavigate={setCurrentPage}
          />
        )}

        {currentPage === 'mri-upload' && (
          <MRIUpload 
            clinicalData={clinicalData}
            onSubmit={handlePrediction}
            onBack={() => setCurrentPage('symptoms')}
          />
        )}

        {currentPage === 'results' && predictionResult && (
          <PredictionDashboard 
            result={predictionResult}
            onReset={handleReset}
          />
        )}
      </main>

      <footer className="app-footer">
        <p>
          © 2026 PAM Prediction System | Research Prototype | 
          Not for Clinical Use
        </p>
      </footer>
    </div>
  );
}

export default App;
