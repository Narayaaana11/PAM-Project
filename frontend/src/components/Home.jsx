import React from 'react';
import './Home.css';

const Home = ({ onNavigate }) => {
  return (
    <div className="home-container">
      <div className="hero-section">
        <div className="hero-content">
          <h1 className="hero-title">
            🧠 PAM Early Prediction System
          </h1>
          <p className="hero-subtitle">
            AI-Powered Early Detection of Primary Amoebic Meningoencephalitis
          </p>
          <p className="hero-description">
            A Feature-Optimized Machine Learning Approach combining clinical symptoms
            and MRI brain scans for rapid PAM diagnosis.
          </p>
          
          <button className="cta-button" onClick={() => onNavigate('symptoms')}>
            Start Diagnosis
          </button>
        </div>
      </div>

      <div className="info-section">
        <h2 className="section-title">Understanding PAM</h2>
        
        <div className="info-grid">
          <div className="info-card">
            <div className="info-icon">⚠️</div>
            <h3>What is PAM?</h3>
            <p>
              Primary Amoebic Meningoencephalitis is a rare but fatal brain infection
              caused by Naegleria fowleri, commonly found in warm freshwater.
            </p>
          </div>

          <div className="info-card">
            <div className="info-icon">📊</div>
            <h3>Why Early Detection?</h3>
            <p>
              PAM has a &gt;97% fatality rate. Early symptoms resemble common infections,
              making rapid diagnosis critical for patient survival.
            </p>
          </div>

          <div className="info-card">
            <div className="info-icon">🤖</div>
            <h3>How It Works</h3>
            <p>
              Our ML system analyzes 11 clinical features and optional MRI scans using
              SVM, Random Forest, and XGBoost models with 91% accuracy.
            </p>
          </div>
        </div>
      </div>

      <div className="features-section">
        <h2 className="section-title">System Features</h2>
        
        <div className="features-grid">
          <div className="feature-item">
            <span className="feature-icon">✨</span>
            <span className="feature-text">Multi-modal Analysis (Clinical + MRI)</span>
          </div>
          <div className="feature-item">
            <span className="feature-icon">🔬</span>
            <span className="feature-text">Feature Optimization (PCA, RFE, Chi-Square)</span>
          </div>
          <div className="feature-item">
            <span className="feature-icon">🎯</span>
            <span className="feature-text">91% Prediction Accuracy</span>
          </div>
          <div className="feature-item">
            <span className="feature-icon">⚡</span>
            <span className="feature-text">Real-time Results</span>
          </div>
          <div className="feature-item">
            <span className="feature-icon">📈</span>
            <span className="feature-text">Confidence Scoring</span>
          </div>
          <div className="feature-item">
            <span className="feature-icon">🔒</span>
            <span className="feature-text">Privacy-focused Design</span>
          </div>
        </div>
      </div>

      <div className="disclaimer-section">
        <h3>⚕️ Medical Disclaimer</h3>
        <p>
          This is a research prototype and educational tool. It is <strong>NOT</strong> intended
          for clinical diagnosis or medical decision-making. Always consult qualified healthcare
          professionals for medical advice.
        </p>
      </div>
    </div>
  );
};

export default Home;
