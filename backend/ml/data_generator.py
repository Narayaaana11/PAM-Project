"""
Synthetic PAM Clinical Data Generator

Generates realistic synthetic medical data for PAM prediction training.
Simulates clinical symptoms and CSF lab values for both PAM-positive and negative cases.
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)


class PAMDataGenerator:
    """Generate synthetic clinical data for PAM prediction"""
    
    def __init__(self, n_samples=2000, pam_prevalence=0.05):
        """
        Initialize data generator
        
        Args:
            n_samples: Total number of samples to generate
            pam_prevalence: Percentage of PAM-positive cases (default 5%)
        """
        self.n_samples = n_samples
        self.pam_prevalence = pam_prevalence
        self.n_pam_cases = int(n_samples * pam_prevalence)
        self.n_normal_cases = n_samples - self.n_pam_cases
    
    def generate_pam_positive_cases(self, n):
        """Generate PAM-positive cases with characteristic symptoms"""
        data = {
            # Age: PAM affects younger people (5-25 years peak)
            'age': np.random.normal(18, 10, n).clip(5, 70).astype(int),
            
            # Gender: Slightly more common in males
            'gender': np.random.choice([0, 1], n, p=[0.3, 0.7]),
            
            # High fever is common (90% of PAM cases)
            'fever': np.random.choice([0, 1], n, p=[0.1, 0.9]),
            
            # Severe headache (95% of cases)
            'headache_severity': np.random.choice([3, 4, 5], n, p=[0.2, 0.3, 0.5]),
            
            # Vomiting (85% of cases)
            'vomiting': np.random.choice([0, 1], n, p=[0.15, 0.85]),
            
            # Neck stiffness (80% of cases)
            'neck_stiffness': np.random.choice([0, 1], n, p=[0.2, 0.8]),
            
            # Seizures (60% of cases)
            'seizures': np.random.choice([0, 1], n, p=[0.4, 0.6]),
            
            # Freshwater exposure (critical factor - 95% of PAM cases)
            'freshwater_exposure': np.random.choice([0, 1], n, p=[0.05, 0.95]),
            
            # CSF WBC elevated (100-10,000 cells/μL)
            'csf_wbc': np.random.uniform(100, 10000, n),
            
            # CSF Glucose low (20-60 mg/dL)
            'csf_glucose': np.random.uniform(20, 60, n),
            
            # CSF Protein elevated (50-300 mg/dL)
            'csf_protein': np.random.uniform(50, 300, n),
            
            # Target label
            'pam_label': np.ones(n, dtype=int)
        }
        return pd.DataFrame(data)
    
    def generate_normal_cases(self, n):
        """Generate PAM-negative cases (healthy or other conditions)"""
        data = {
            # Age: More varied distribution
            'age': np.random.randint(5, 70, n),
            
            # Gender: Equal distribution
            'gender': np.random.choice([0, 1], n, p=[0.5, 0.5]),
            
            # Fever less common
            'fever': np.random.choice([0, 1], n, p=[0.6, 0.4]),
            
            # Headache less severe
            'headache_severity': np.random.choice([1, 2, 3, 4, 5], n, 
                                                   p=[0.3, 0.3, 0.2, 0.15, 0.05]),
            
            # Vomiting less common
            'vomiting': np.random.choice([0, 1], n, p=[0.7, 0.3]),
            
            # Neck stiffness less common
            'neck_stiffness': np.random.choice([0, 1], n, p=[0.8, 0.2]),
            
            # Seizures rare
            'seizures': np.random.choice([0, 1], n, p=[0.9, 0.1]),
            
            # Freshwater exposure less common
            'freshwater_exposure': np.random.choice([0, 1], n, p=[0.7, 0.3]),
            
            # CSF WBC normal to slightly elevated (0-100 cells/μL)
            'csf_wbc': np.random.uniform(0, 100, n),
            
            # CSF Glucose normal (50-80 mg/dL)
            'csf_glucose': np.random.uniform(50, 80, n),
            
            # CSF Protein normal (15-50 mg/dL)
            'csf_protein': np.random.uniform(15, 50, n),
            
            # Target label
            'pam_label': np.zeros(n, dtype=int)
        }
        return pd.DataFrame(data)
    
    def generate_dataset(self):
        """Generate complete balanced dataset"""
        print(f"🔹 Generating {self.n_pam_cases} PAM-positive cases...")
        pam_positive = self.generate_pam_positive_cases(self.n_pam_cases)
        
        print(f"🔹 Generating {self.n_normal_cases} PAM-negative cases...")
        pam_negative = self.generate_normal_cases(self.n_normal_cases)
        
        # Combine and shuffle
        df = pd.concat([pam_positive, pam_negative], ignore_index=True)
        df = df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        print(f"\n✅ Dataset generated successfully!")
        print(f"   Total samples: {len(df)}")
        print(f"   PAM-positive: {df['pam_label'].sum()} ({df['pam_label'].mean()*100:.1f}%)")
        print(f"   PAM-negative: {(1-df['pam_label']).sum()} ({(1-df['pam_label'].mean())*100:.1f}%)")
        
        return df
    
    def save_dataset(self, df, filepath='data/clinical_data.csv'):
        """Save dataset to CSV"""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        df.to_csv(filepath, index=False)
        print(f"\n💾 Dataset saved to: {filepath}")
        return filepath
    
    def get_feature_statistics(self, df):
        """Display feature statistics"""
        print("\n📊 Feature Statistics:")
        print("=" * 60)
        
        # Separate by class
        pam_pos = df[df['pam_label'] == 1]
        pam_neg = df[df['pam_label'] == 0]
        
        print(f"\n{'Feature':<25} {'PAM+':<15} {'PAM-':<15}")
        print("-" * 60)
        
        numeric_features = ['age', 'headache_severity', 'csf_wbc', 'csf_glucose', 'csf_protein']
        for feat in numeric_features:
            print(f"{feat:<25} {pam_pos[feat].mean():>10.2f}     {pam_neg[feat].mean():>10.2f}")
        
        print("\n" + "=" * 60)


def main():
    """Main execution function"""
    print("=" * 70)
    print("🧠 PAM Clinical Data Generator")
    print("=" * 70)
    
    # Initialize generator
    generator = PAMDataGenerator(n_samples=2000, pam_prevalence=0.05)
    
    # Generate dataset
    df = generator.generate_dataset()
    
    # Show statistics
    generator.get_feature_statistics(df)
    
    # Save to file
    generator.save_dataset(df)
    
    print("\n✅ Data generation complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
