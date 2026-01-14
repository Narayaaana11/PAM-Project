import React, { useState } from 'react';
import './SymptomForm.css';

const SymptomForm = ({ onSubmit, onNavigate }) => {
  const [formData, setFormData] = useState({
    age: '',
    gender: '1',
    fever: '0',
    headache_severity: '1',
    vomiting: '0',
    neck_stiffness: '0',
    seizures: '0',
    freshwater_exposure: '0',
    csf_wbc: '',
    csf_glucose: '',
    csf_protein: '',
  });

  const [errors, setErrors] = useState({});

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    
    // Clear error for this field
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: null
      }));
    }
  };

  const validate = () => {
    const newErrors = {};

    if (!formData.age || formData.age < 1 || formData.age > 120) {
      newErrors.age = 'Age must be between 1 and 120';
    }

    if (!formData.csf_wbc || formData.csf_wbc < 0) {
      newErrors.csf_wbc = 'CSF WBC count must be a positive number';
    }

    if (!formData.csf_glucose || formData.csf_glucose < 0) {
      newErrors.csf_glucose = 'CSF Glucose must be a positive number';
    }

    if (!formData.csf_protein || formData.csf_protein < 0) {
      newErrors.csf_protein = 'CSF Protein must be a positive number';
    }

    return newErrors;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    const validationErrors = validate();
    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    // Convert to numbers
    const processedData = {
      age: parseInt(formData.age),
      gender: parseInt(formData.gender),
      fever: parseInt(formData.fever),
      headache_severity: parseInt(formData.headache_severity),
      vomiting: parseInt(formData.vomiting),
      neck_stiffness: parseInt(formData.neck_stiffness),
      seizures: parseInt(formData.seizures),
      freshwater_exposure: parseInt(formData.freshwater_exposure),
      csf_wbc: parseFloat(formData.csf_wbc),
      csf_glucose: parseFloat(formData.csf_glucose),
      csf_protein: parseFloat(formData.csf_protein),
    };

    onSubmit(processedData);
  };

  const fillSampleData = () => {
    setFormData({
      age: '15',
      gender: '1',
      fever: '1',
      headache_severity: '5',
      vomiting: '1',
      neck_stiffness: '1',
      seizures: '1',
      freshwater_exposure: '1',
      csf_wbc: '500',
      csf_glucose: '45',
      csf_protein: '150',
    });
  };

  return (
    <div className="symptom-form-container">
      <div className="form-header">
        <button className="back-button" onClick={() => onNavigate('home')}>
          ← Back to Home
        </button>
        <h2>Clinical Symptom Assessment</h2>
        <p className="form-subtitle">Enter patient clinical data for PAM prediction</p>
      </div>

      <form onSubmit={handleSubmit} className="symptom-form">
        {/* Demographics */}
        <div className="form-section">
          <h3 className="section-title">📋 Demographics</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="age">Age *</label>
              <input
                type="number"
                id="age"
                name="age"
                value={formData.age}
                onChange={handleChange}
                min="1"
                max="120"
                required
              />
              {errors.age && <span className="error">{errors.age}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="gender">Gender *</label>
              <select
                id="gender"
                name="gender"
                value={formData.gender}
                onChange={handleChange}
                required
              >
                <option value="0">Female</option>
                <option value="1">Male</option>
              </select>
            </div>
          </div>
        </div>

        {/* Symptoms */}
        <div className="form-section">
          <h3 className="section-title">🌡️ Symptoms</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="fever">Fever *</label>
              <select
                id="fever"
                name="fever"
                value={formData.fever}
                onChange={handleChange}
                required
              >
                <option value="0">No</option>
                <option value="1">Yes</option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="headache_severity">Headache Severity *</label>
              <select
                id="headache_severity"
                name="headache_severity"
                value={formData.headache_severity}
                onChange={handleChange}
                required
              >
                <option value="1">Mild</option>
                <option value="2">Moderate</option>
                <option value="3">Noticeable</option>
                <option value="4">Severe</option>
                <option value="5">Extremely Severe</option>
              </select>
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="vomiting">Vomiting *</label>
              <select
                id="vomiting"
                name="vomiting"
                value={formData.vomiting}
                onChange={handleChange}
                required
              >
                <option value="0">No</option>
                <option value="1">Yes</option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="neck_stiffness">Neck Stiffness *</label>
              <select
                id="neck_stiffness"
                name="neck_stiffness"
                value={formData.neck_stiffness}
                onChange={handleChange}
                required
              >
                <option value="0">No</option>
                <option value="1">Yes</option>
              </select>
            </div>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="seizures">Seizures *</label>
              <select
                id="seizures"
                name="seizures"
                value={formData.seizures}
                onChange={handleChange}
                required
              >
                <option value="0">No</option>
                <option value="1">Yes</option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="freshwater_exposure">Freshwater Exposure *</label>
              <select
                id="freshwater_exposure"
                name="freshwater_exposure"
                value={formData.freshwater_exposure}
                onChange={handleChange}
                required
              >
                <option value="0">No</option>
                <option value="1">Yes</option>
              </select>
              <small className="help-text">Swimming in lakes, rivers, or hot springs in past 2 weeks</small>
            </div>
          </div>
        </div>

        {/* CSF Lab Values */}
        <div className="form-section">
          <h3 className="section-title">🔬 CSF Lab Values</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="csf_wbc">CSF WBC Count (cells/μL) *</label>
              <input
                type="number"
                id="csf_wbc"
                name="csf_wbc"
                value={formData.csf_wbc}
                onChange={handleChange}
                step="0.1"
                min="0"
                required
              />
              {errors.csf_wbc && <span className="error">{errors.csf_wbc}</span>}
              <small className="help-text">Normal: 0-5 cells/μL</small>
            </div>

            <div className="form-group">
              <label htmlFor="csf_glucose">CSF Glucose (mg/dL) *</label>
              <input
                type="number"
                id="csf_glucose"
                name="csf_glucose"
                value={formData.csf_glucose}
                onChange={handleChange}
                step="0.1"
                min="0"
                required
              />
              {errors.csf_glucose && <span className="error">{errors.csf_glucose}</span>}
              <small className="help-text">Normal: 50-80 mg/dL</small>
            </div>

            <div className="form-group">
              <label htmlFor="csf_protein">CSF Protein (mg/dL) *</label>
              <input
                type="number"
                id="csf_protein"
                name="csf_protein"
                value={formData.csf_protein}
                onChange={handleChange}
                step="0.1"
                min="0"
                required
              />
              {errors.csf_protein && <span className="error">{errors.csf_protein}</span>}
              <small className="help-text">Normal: 15-45 mg/dL</small>
            </div>
          </div>
        </div>

        <div className="form-actions">
          <button type="button" className="sample-button" onClick={fillSampleData}>
            Fill Sample Data
          </button>
          <button type="submit" className="submit-button">
            Continue to MRI Upload →
          </button>
        </div>
      </form>
    </div>
  );
};

export default SymptomForm;
