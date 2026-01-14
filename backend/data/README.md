# Data Directory

This directory will contain the generated synthetic PAM clinical dataset.

## Generated Files

After running `python ml/data_generator.py`, the following file will be created:

- **clinical_data.csv** - Synthetic PAM patient data (2000 samples by default)

## Dataset Structure

The CSV file contains the following columns:

### Features (11 clinical inputs)

1. age - Patient age (5-70 years)
2. gender - 0=Female, 1=Male
3. fever - 0=No, 1=Yes
4. headache_severity - Scale 1-5
5. vomiting - 0=No, 1=Yes
6. neck_stiffness - 0=No, 1=Yes
7. seizures - 0=No, 1=Yes
8. freshwater_exposure - 0=No, 1=Yes (swimming in lakes/rivers)
9. csf_wbc - CSF White Blood Cell count (cells/μL)
10. csf_glucose - CSF Glucose level (mg/dL)
11. csf_protein - CSF Protein level (mg/dL)

### Target Variable

- **pam_label** - 0=No PAM, 1=PAM Detected

## Sample Statistics

- Total samples: 2000 (configurable)
- PAM-positive cases: ~5% (100 samples)
- PAM-negative cases: ~95% (1900 samples)
- Balanced features with realistic distributions

## Note

This file is excluded from version control (.gitignore) as it's a generated artifact.
Run `python ml/data_generator.py` to create it.
