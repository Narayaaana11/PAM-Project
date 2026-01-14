"""
FastAPI Backend for PAM Prediction System

Provides REST API endpoints for:
- Health check
- PAM prediction (clinical data only)
- PAM prediction with MRI image
- Model metrics
"""

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import uvicorn
import os
import sys
from typing import Optional
import json

# Add ml module to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'ml'))

from ml.predictor import PAMPredictor

# Initialize FastAPI app
app = FastAPI(
    title="PAM Early Prediction API",
    description="AI-powered early detection of Primary Amoebic Meningoencephalitis",
    version="1.0.0"
)

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global predictor instance
predictor = None


class ClinicalData(BaseModel):
    """Clinical symptom data schema"""
    age: int = Field(..., ge=1, le=120, description="Patient age")
    gender: int = Field(..., ge=0, le=1, description="Gender: 0=Female, 1=Male")
    fever: int = Field(..., ge=0, le=1, description="Fever: 0=No, 1=Yes")
    headache_severity: int = Field(..., ge=1, le=5, description="Headache severity (1-5)")
    vomiting: int = Field(..., ge=0, le=1, description="Vomiting: 0=No, 1=Yes")
    neck_stiffness: int = Field(..., ge=0, le=1, description="Neck stiffness: 0=No, 1=Yes")
    seizures: int = Field(..., ge=0, le=1, description="Seizures: 0=No, 1=Yes")
    freshwater_exposure: int = Field(..., ge=0, le=1, description="Freshwater exposure: 0=No, 1=Yes")
    csf_wbc: float = Field(..., ge=0, description="CSF WBC count (cells/μL)")
    csf_glucose: float = Field(..., ge=0, description="CSF glucose (mg/dL)")
    csf_protein: float = Field(..., ge=0, description="CSF protein (mg/dL)")


@app.on_event("startup")
async def startup_event():
    """Initialize predictor on startup"""
    global predictor
    
    print("\n" + "=" * 70)
    print("🚀 Starting PAM Prediction API")
    print("=" * 70)
    
    try:
        predictor = PAMPredictor(
            model_path='models/best_model.pkl',
            preprocessor_path='models/preprocessor.pkl',
            optimizer_path='models/feature_optimizer.pkl'
        )
        print("✅ Predictor initialized successfully!")
    except FileNotFoundError as e:
        print(f"\n⚠️  Warning: {e}")
        print("⚠️  Model files not found. Please run training first:")
        print("   cd backend")
        print("   python ml/data_generator.py")
        print("   python ml/model_training.py")
        print("\n⚠️  API will start but predictions will fail until models are trained.")
    
    print("\n🌐 API Server Ready!")
    print("=" * 70)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "PAM Early Prediction API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "predict_clinical": "/predict/clinical",
            "predict_full": "/predict",
            "metrics": "/metrics"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    if predictor is None:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "message": "Predictor not initialized. Please train models first."
            }
        )
    
    return {
        "status": "healthy",
        "model_loaded": True,
        "model_info": predictor.get_model_info()
    }


@app.post("/predict/clinical")
async def predict_clinical_only(data: ClinicalData):
    """
    Predict PAM using clinical data only (no MRI)
    
    Args:
        data: Clinical symptom data
        
    Returns:
        Prediction result with confidence scores
    """
    if predictor is None:
        raise HTTPException(
            status_code=503,
            detail="Predictor not initialized. Please train models first."
        )
    
    try:
        # Convert to dictionary
        clinical_dict = data.dict()
        
        # Make prediction
        result = predictor.predict_from_clinical_data(clinical_dict)
        
        return {
            "success": True,
            "prediction": result
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict")
async def predict_with_mri(
    symptoms: str = Form(...),
    mri_image: UploadFile = File(...)
):
    """
    Predict PAM using clinical data + MRI image
    
    Args:
        symptoms: JSON string of clinical symptoms
        mri_image: Uploaded MRI brain scan image
        
    Returns:
        Prediction result with confidence scores
    """
    if predictor is None:
        raise HTTPException(
            status_code=503,
            detail="Predictor not initialized. Please train models first."
        )
    
    try:
        # Parse symptoms JSON
        try:
            clinical_dict = json.loads(symptoms)
        except json.JSONDecodeError:
            raise HTTPException(status_code=400, detail="Invalid symptoms JSON format")
        
        # Validate required fields
        required_fields = [
            'age', 'gender', 'fever', 'headache_severity',
            'vomiting', 'neck_stiffness', 'seizures', 'freshwater_exposure',
            'csf_wbc', 'csf_glucose', 'csf_protein'
        ]
        
        missing_fields = [f for f in required_fields if f not in clinical_dict]
        if missing_fields:
            raise HTTPException(
                status_code=400,
                detail=f"Missing required fields: {', '.join(missing_fields)}"
            )
        
        # Read MRI image
        image_bytes = await mri_image.read()
        
        # Validate image
        if len(image_bytes) == 0:
            raise HTTPException(status_code=400, detail="Empty image file")
        
        # Make prediction
        result = predictor.predict_with_mri(clinical_dict, image_bytes)
        
        return {
            "success": True,
            "prediction": result,
            "image_info": {
                "filename": mri_image.filename,
                "size_kb": len(image_bytes) / 1024
            }
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@app.get("/metrics")
async def get_model_metrics():
    """Get trained model performance metrics"""
    if predictor is None:
        raise HTTPException(
            status_code=503,
            detail="Predictor not initialized. Please train models first."
        )
    
    try:
        info = predictor.get_model_info()
        return {
            "success": True,
            "model_info": info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/test")
async def test_endpoint():
    """Test endpoint for debugging"""
    return {
        "success": True,
        "message": "Test endpoint working!",
        "predictor_loaded": predictor is not None
    }


if __name__ == "__main__":
    # Run server
    print("\n🌐 Starting FastAPI server...")
    print("📍 API will be available at: http://localhost:8000")
    print("📚 API docs available at: http://localhost:8000/docs")
    
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
