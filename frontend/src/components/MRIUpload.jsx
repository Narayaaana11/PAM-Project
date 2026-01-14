import React, { useState } from 'react';
import './MRIUpload.css';

const MRIUpload = ({ clinicalData, onSubmit, onBack }) => {
  const [mriImage, setMriImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    
    if (!file) return;

    // Validate file type
    const validTypes = ['image/jpeg', 'image/jpg', 'image/png'];
    if (!validTypes.includes(file.type)) {
      setError('Please upload a valid image file (JPG, PNG)');
      return;
    }

    // Validate file size (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
      setError('Image size must be less than 10MB');
      return;
    }

    setError(null);
    setMriImage(file);

    // Create preview
    const reader = new FileReader();
    reader.onloadend = () => {
      setImagePreview(reader.result);
    };
    reader.readAsDataURL(file);
  };

  const handleSubmit = async (withMRI) => {
    setLoading(true);
    setError(null);

    try {
      await onSubmit(clinicalData, withMRI ? mriImage : null);
    } catch (err) {
      setError(err.message || 'Prediction failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const clearImage = () => {
    setMriImage(null);
    setImagePreview(null);
    setError(null);
  };

  return (
    <div className="mri-upload-container">
      <div className="upload-header">
        <button className="back-button" onClick={onBack}>
          ← Back to Symptoms
        </button>
        <h2>MRI Brain Scan Upload</h2>
        <p className="upload-subtitle">
          Upload T1-weighted MRI brain scan for enhanced prediction accuracy
        </p>
        
        <div className="info-banner" style={{
          backgroundColor: '#fff3cd',
          border: '1px solid #ffc107',
          borderRadius: '8px',
          padding: '12px 16px',
          marginTop: '16px',
          display: 'flex',
          alignItems: 'center',
          gap: '10px'
        }}>
          <span style={{ fontSize: '20px' }}>ℹ️</span>
          <span style={{ fontSize: '14px', color: '#856404' }}>
            <strong>Note:</strong> MRI analysis requires TensorFlow. For now, please use <strong>"Clinical Data Only"</strong> option below for predictions.
          </span>
        </div>
      </div>

      <div className="upload-content">
        <div className="upload-section">
          <div className="upload-box">
            {!imagePreview ? (
              <label htmlFor="mri-input" className="upload-label">
                <div className="upload-icon">🧠</div>
                <h3>Click to Upload MRI Scan</h3>
                <p>Supports JPG, PNG (Max 10MB)</p>
                <input
                  type="file"
                  id="mri-input"
                  accept="image/jpeg,image/jpg,image/png"
                  onChange={handleImageChange}
                  style={{ display: 'none' }}
                />
              </label>
            ) : (
              <div className="image-preview-container">
                <img src={imagePreview} alt="MRI Preview" className="image-preview" />
                <button className="clear-button" onClick={clearImage}>
                  ✕ Remove Image
                </button>
              </div>
            )}
          </div>

          {error && (
            <div className="error-message">
              <span className="error-icon">⚠️</span>
              {error}
            </div>
          )}

          <div className="info-box">
            <h4>📌 Image Guidelines</h4>
            <ul>
              <li>T1-weighted brain MRI scan preferred</li>
              <li>Clear, centered brain image</li>
              <li>Axial, sagittal, or coronal view acceptable</li>
              <li>File formats: JPG, PNG</li>
              <li>Maximum file size: 10MB</li>
            </ul>
          </div>
        </div>

        <div className="action-section">
          <div className="prediction-options">
            <div className="option-card">
              <h3>🎯 Option 1: Clinical Data Only</h3>
              <p>
                Get prediction based on symptoms and lab values alone.
                Faster processing, good baseline accuracy.
              </p>
              <button
                className="option-button clinical-only"
                onClick={() => handleSubmit(false)}
                disabled={loading}
              >
                {loading ? 'Processing...' : 'Predict without MRI'}
              </button>
            </div>

            <div className="option-card">
              <h3>🔬 Option 2: Clinical Data + MRI</h3>
              <p>
                Enhanced prediction combining symptoms, labs, and MRI features.
                Higher accuracy with multi-modal analysis.
              </p>
              <button
                className="option-button full-analysis"
                onClick={() => handleSubmit(true)}
                disabled={loading || !mriImage}
              >
                {loading ? 'Processing...' : 'Predict with MRI'}
              </button>
              {!mriImage && (
                <small className="option-note">Upload MRI to enable</small>
              )}
            </div>
          </div>
        </div>
      </div>

      {loading && (
        <div className="loading-overlay">
          <div className="loading-spinner"></div>
          <p>Analyzing data with AI models...</p>
        </div>
      )}
    </div>
  );
};

export default MRIUpload;
