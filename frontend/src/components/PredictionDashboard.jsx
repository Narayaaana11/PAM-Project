import React from 'react';
import './PredictionDashboard.css';

const PredictionDashboard = ({ result, onReset }) => {
  const isPAM = result.prediction === 1;
  const confidence = (result.confidence * 100).toFixed(1);

  return (
    <div className="dashboard-container">
      <div className="dashboard-content">
        <h2 className="dashboard-title">PAM Prediction Results</h2>

        {/* Main Prediction Card */}
        <div className={`prediction-card ${isPAM ? 'pam-detected' : 'no-pam'}`}>
          <div className="prediction-icon">
            {isPAM ? '⚠️' : '✅'}
          </div>
          <h3 className="prediction-label">{result.prediction_label}</h3>
          <div className="confidence-section">
            <div className="confidence-label">Confidence Level</div>
            <div className="confidence-value">{confidence}%</div>
            <div className="confidence-bar">
              <div 
                className="confidence-fill" 
                style={{ width: `${confidence}%` }}
              ></div>
            </div>
          </div>
        </div>

        {/* Probability Breakdown */}
        <div className="probability-section">
          <h4>Probability Breakdown</h4>
          <div className="probability-grid">
            <div className="probability-item">
              <div className="probability-header">
                <span className="probability-icon danger">⚠️</span>
                <span className="probability-title">PAM Positive</span>
              </div>
              <div className="probability-value">
                {(result.probability_pam * 100).toFixed(1)}%
              </div>
              <div className="probability-bar">
                <div 
                  className="probability-fill danger" 
                  style={{ width: `${result.probability_pam * 100}%` }}
                ></div>
              </div>
            </div>

            <div className="probability-item">
              <div className="probability-header">
                <span className="probability-icon safe">✓</span>
                <span className="probability-title">PAM Negative</span>
              </div>
              <div className="probability-value">
                {(result.probability_no_pam * 100).toFixed(1)}%
              </div>
              <div className="probability-bar">
                <div 
                  className="probability-fill safe" 
                  style={{ width: `${result.probability_no_pam * 100}%` }}
                ></div>
              </div>
            </div>
          </div>
        </div>

        {/* Model Information */}
        <div className="model-info-section">
          <h4>Analysis Details</h4>
          <div className="info-grid">
            <div className="info-item">
              <span className="info-label">Model Used:</span>
              <span className="info-value">{result.model_used}</span>
            </div>
            {result.features_used && (
              <>
                <div className="info-item">
                  <span className="info-label">Clinical Features:</span>
                  <span className="info-value">{result.features_used.clinical}</span>
                </div>
                <div className="info-item">
                  <span className="info-label">MRI Features:</span>
                  <span className="info-value">{result.features_used.mri}</span>
                </div>
                <div className="info-item">
                  <span className="info-label">Total Features:</span>
                  <span className="info-value">{result.features_used.total}</span>
                </div>
              </>
            )}
          </div>
        </div>

        {/* Clinical Recommendation */}
        <div className={`recommendation-section ${isPAM ? 'urgent' : 'normal'}`}>
          <h4>
            {isPAM ? '🚨 Urgent Clinical Action Required' : '📋 Clinical Recommendations'}
          </h4>
          {isPAM ? (
            <div className="recommendation-content">
              <p><strong>HIGH RISK - Immediate Action Required:</strong></p>
              <ul>
                <li>Immediately consult infectious disease specialist</li>
                <li>Consider empirical treatment with Amphotericin B</li>
                <li>Perform confirmatory CSF analysis and PCR testing</li>
                <li>Monitor neurological status closely</li>
                <li>Isolate patient and implement infection control protocols</li>
              </ul>
              <div className="warning-box">
                ⚠️ PAM is a medical emergency with &gt;97% fatality rate. Early treatment is critical.
              </div>
            </div>
          ) : (
            <div className="recommendation-content">
              <p><strong>Low Risk - Standard Care:</strong></p>
              <ul>
                <li>Continue monitoring patient symptoms</li>
                <li>Consider alternative diagnoses (viral/bacterial meningitis)</li>
                <li>Follow standard treatment protocols</li>
                <li>Repeat assessment if symptoms worsen</li>
              </ul>
              <div className="info-box">
                ℹ️ While PAM is unlikely, continue standard medical evaluation.
              </div>
            </div>
          )}
        </div>

        {/* Medical Disclaimer */}
        <div className="disclaimer-box">
          <h5>⚕️ Medical Disclaimer</h5>
          <p>
            This AI prediction is for <strong>research and educational purposes only</strong>.
            It should NOT replace professional medical judgment. Always consult qualified
            healthcare providers for diagnosis and treatment decisions.
          </p>
        </div>

        {/* Actions */}
        <div className="dashboard-actions">
          <button className="print-button" onClick={() => window.print()}>
            🖨️ Print Report
          </button>
          <button className="reset-button" onClick={onReset}>
            🔄 New Prediction
          </button>
        </div>
      </div>
    </div>
  );
};

export default PredictionDashboard;
