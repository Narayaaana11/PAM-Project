"""
Feature Extraction Module

Extracts features from MRI brain images using pre-trained CNN models.
Uses ResNet50 as a feature extractor.
"""

import numpy as np
import cv2
from PIL import Image
import io

# Optional TensorFlow import
try:
    from tensorflow.keras.applications import ResNet50
    from tensorflow.keras.applications.resnet50 import preprocess_input
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False
    ResNet50 = None
    preprocess_input = None


class MRIFeatureExtractor:
    """Extract deep features from MRI brain images using ResNet50"""
    
    def __init__(self, model_name='resnet50'):
        """
        Initialize feature extractor with pre-trained CNN
        
        Args:
            model_name: CNN architecture to use (default: resnet50)
        """
        if not TENSORFLOW_AVAILABLE:
            raise ImportError("TensorFlow is required for MRI feature extraction. Install with: pip install tensorflow")
        
        print(f"🔹 Loading {model_name.upper()} model for feature extraction...")
        
        # Load pre-trained ResNet50 without top classification layer
        self.model = ResNet50(
            weights='imagenet',
            include_top=False,  # Remove classification layer
            pooling='avg',  # Global average pooling
            input_shape=(224, 224, 3)
        )
        
        # Make model non-trainable (we only use it for feature extraction)
        self.model.trainable = False
        
        self.input_size = (224, 224)
        print(f"✅ Model loaded successfully!")
        print(f"   Output feature dimension: {self.model.output_shape[-1]}")
    
    def preprocess_image(self, image_input):
        """
        Preprocess MRI image for CNN
        
        Args:
            image_input: Can be file path, numpy array, or PIL Image
            
        Returns:
            Preprocessed numpy array ready for CNN
        """
        # Handle different input types
        if isinstance(image_input, str):
            # File path
            img = cv2.imread(image_input)
            if img is None:
                raise ValueError(f"Failed to load image from {image_input}")
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        elif isinstance(image_input, bytes):
            # Bytes from file upload
            img = Image.open(io.BytesIO(image_input))
            img = np.array(img)
            if len(img.shape) == 2:  # Grayscale
                img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        
        elif isinstance(image_input, np.ndarray):
            # Already numpy array
            img = image_input
            if len(img.shape) == 2:  # Grayscale
                img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
        
        else:
            raise ValueError(f"Unsupported image input type: {type(image_input)}")
        
        # Resize to target size
        img_resized = cv2.resize(img, self.input_size)
        
        # Convert to float and normalize
        img_normalized = img_resized.astype(np.float32)
        
        return img_normalized
    
    def extract_features(self, image_input):
        """
        Extract deep features from a single MRI image
        
        Args:
            image_input: Image file path, bytes, or numpy array
            
        Returns:
            Feature vector (numpy array of shape (2048,))
        """
        # Preprocess image
        img = self.preprocess_image(image_input)
        
        # Add batch dimension
        img_batch = np.expand_dims(img, axis=0)
        
        # Apply ResNet50 preprocessing
        img_preprocessed = preprocess_input(img_batch)
        
        # Extract features
        features = self.model.predict(img_preprocessed, verbose=0)
        
        # Return flattened feature vector
        return features.flatten()
    
    def extract_features_batch(self, image_list):
        """
        Extract features from multiple images
        
        Args:
            image_list: List of image inputs
            
        Returns:
            Feature matrix (numpy array of shape (n_images, 2048))
        """
        print(f"🔹 Extracting features from {len(image_list)} images...")
        
        features_list = []
        for i, img_input in enumerate(image_list):
            try:
                features = self.extract_features(img_input)
                features_list.append(features)
                
                if (i + 1) % 10 == 0:
                    print(f"   Processed {i + 1}/{len(image_list)} images")
            
            except Exception as e:
                print(f"⚠️  Error processing image {i}: {e}")
                # Use zero vector for failed images
                features_list.append(np.zeros(2048))
        
        feature_matrix = np.vstack(features_list)
        print(f"✅ Feature extraction complete! Shape: {feature_matrix.shape}")
        
        return feature_matrix
    
    def get_feature_dimension(self):
        """Return the dimension of extracted features"""
        return self.model.output_shape[-1]


class CombinedFeatureExtractor:
    """Combine clinical symptoms and MRI features"""
    
    def __init__(self):
        self.mri_extractor = MRIFeatureExtractor()
    
    def combine_features(self, clinical_features, mri_image):
        """
        Combine clinical and MRI features into single feature vector
        
        Args:
            clinical_features: Numpy array of clinical symptoms (11 features)
            mri_image: MRI image input
            
        Returns:
            Combined feature vector (clinical + MRI features)
        """
        # Extract MRI features
        mri_features = self.mri_extractor.extract_features(mri_image)
        
        # Ensure clinical features is 1D array
        if len(clinical_features.shape) > 1:
            clinical_features = clinical_features.flatten()
        
        # Concatenate features
        combined = np.concatenate([clinical_features, mri_features])
        
        return combined
    
    def get_combined_dimension(self, n_clinical_features=11):
        """Get total feature dimension after combining"""
        mri_dim = self.mri_extractor.get_feature_dimension()
        return n_clinical_features + mri_dim


def main():
    """Test feature extraction"""
    print("=" * 70)
    print("🧪 Testing MRI Feature Extraction")
    print("=" * 70)
    
    # Initialize extractor
    extractor = MRIFeatureExtractor()
    
    # Create a dummy MRI image for testing
    dummy_mri = np.random.randint(0, 255, (256, 256, 3), dtype=np.uint8)
    
    # Extract features
    print("\n🔹 Extracting features from test image...")
    features = extractor.extract_features(dummy_mri)
    
    print(f"\n✅ Feature extraction successful!")
    print(f"   Feature vector shape: {features.shape}")
    print(f"   Feature vector sample (first 10): {features[:10]}")
    
    # Test combined features
    print("\n" + "=" * 70)
    print("🧪 Testing Combined Feature Extraction")
    print("=" * 70)
    
    combined_extractor = CombinedFeatureExtractor()
    
    # Dummy clinical features
    clinical_features = np.random.randn(11)
    
    # Combine features
    combined = combined_extractor.combine_features(clinical_features, dummy_mri)
    
    print(f"\n✅ Combined features:")
    print(f"   Clinical features: {len(clinical_features)}")
    print(f"   MRI features: {extractor.get_feature_dimension()}")
    print(f"   Total combined: {len(combined)}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
