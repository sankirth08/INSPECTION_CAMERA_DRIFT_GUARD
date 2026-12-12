**# Inspection Camera Drift Guard**



\### Detect Camera Drift Before It Causes Manufacturing Defects



An AI-powered camera monitoring system designed to identify changes in industrial inspection conditions and determine when a defect detection model can no longer be trusted.



**## Project Overview**



In manufacturing industries, computer vision systems are used to inspect products and identify defects. However, changes in camera position, lighting conditions, image clarity, and color appearance can affect model performance.



\*\*Inspection Camera Drift Guard\*\* addresses this problem by monitoring incoming inspection images and detecting potential camera or environmental drift.



Instead of incorrectly classifying every unusual image as a defective product, the system provides two separate decisions:



\- \*\*CAMERA OK:\*\* Inspection conditions are within the expected range.

\- \*\*RECHECK CAMERA:\*\* Camera or environmental conditions may have changed. Recheck the inspection setup before trusting the defect prediction.



**## Problem Statement**



A defect detection model that performs well during installation may become unreliable when:



\- Lighting conditions become dim or brighter.

\- Camera focus changes and images become blurred.

\- Camera position or viewing angle changes.

\- Image colors or appearance change over time.



These changes can cause incorrect inspection results and allow defective products to pass quality control.



**## Project Objectives**



\- Establish a reference representation of normal inspection images.

\- Extract image embeddings using DINOv2.

\- Detect changes in incoming images using embedding-distance analysis.

\- Simulate camera drift conditions.

\- Calibrate a drift detection threshold.

\- Generate camera monitoring alerts.

\- Separate camera reliability warnings from product defect decisions.

\- Provide a dashboard and API for monitoring.



**## System Architecture**



```text

&#x20;         Inspection Camera

&#x20;                |

&#x20;                v

&#x20;         Input Image

&#x20;                |

&#x20;                v

&#x20;          Preprocessing

&#x20;                |

&#x20;                v

&#x20;         DINOv2 Embeddings

&#x20;                |

&#x20;                v

&#x20;        Drift Score Calculation

&#x20;                |

&#x20;                v

&#x20;        Threshold Comparison

&#x20;                |

&#x20;         +------+------+

&#x20;         |             |

&#x20;         v             v

&#x20;      CAMERA OK    RECHECK CAMERA

&#x20;         |             |

&#x20;         v             v

&#x20;    Continue       Inspect Camera

&#x20;    Inspection     and Conditions

```



**## Camera Drift Conditions**



The project considers four simulated camera drift conditions:



| Drift Type | Description |

|---|---|

| Dim | Reduced image brightness |

| Blur | Reduced image sharpness |

| Tilt | Changed camera viewing angle |

| Recolour | Changes in image color appearance |



**## Technologies Used**



\- Python

\- PyTorch

\- TorchVision

\- DINOv2

\- EfficientAD (planned defect-detection integration)

\- NumPy

\- OpenCV

\- Pandas

\- Scikit-learn

\- Matplotlib

\- Streamlit

\- FastAPI

\- Git and GitHub



**## Dataset**



\*\*MVTec AD 2\*\*



The project uses the MVTec AD 2 industrial anomaly detection dataset as its reference dataset.



Dataset information:



https://www.mvtec.com/company/research/datasets/mvtec-ad-2



The dataset contains industrial images representing different inspection scenarios and environmental conditions.



Please obtain the dataset according to its official access and licensing requirements.



**## Project Structure**



```text

inspection-camera-drift-guard/

|

|-- api/

|-- artifacts/

|-- backend/

|-- dashboard/

|-- data/

|   |-- raw/

|   |-- reference/

|   |-- drift/

|   |   |-- dim/

|   |   |-- blur/

|   |   |-- tilt/

|   |   |-- recolour/

|   |-- processed/

|

|-- database/

|-- experiments/

|-- ml/

|-- models/

|-- notebooks/

|-- outputs/

|-- reports/

|-- src/

|-- tests/

|

|-- main.py

|-- config.yaml

|-- requirements.txt

|-- Dockerfile

|-- docker-compose.yml

|-- README.md

```



**## Installation**



\### 1. Clone the Repository



```bash

git clone https://github.com/sankirth08/INSPECTION\_CAMERA\_DRIFT\_GUARD.git

```



\### 2. Navigate to the Project



```bash

cd INSPECTION\_CAMERA\_DRIFT\_GUARD

```



\### 3. Create a Virtual Environment



```bash

python -m venv .venv

```



\### 4. Activate the Environment



Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 5. Install Dependencies



```bash

python -m pip install --upgrade pip

pip install -r requirements.txt

```



\## Run the Dashboard



```bash

python -m streamlit run dashboard/app.py

```



Open:



http://localhost:8501



\## Run the API



```bash

python -m uvicorn api.main:app --reload

```



**API:**



http://127.0.0.1:8000



API documentation:



http://127.0.0.1:8000/docs



\## Expected Output



The system is designed to provide:



\- Reference image embeddings.

\- Drift scores for incoming images.

\- A calibrated drift threshold.

\- Camera condition monitoring.

\- Camera recheck alerts.

\- Evaluation metrics and visualizations.

\- Dashboard-based inspection monitoring.



\*\*Important:\*\* Camera drift detection and product defect detection are separate functions. A camera warning does not automatically mean that the inspected product is defective.



\## Future Enhancements



\- Integrate a fully trained EfficientAD defect detection model.

\- Implement real-time industrial camera integration.

\- Add automatic camera calibration recommendations.

\- Introduce continuous drift monitoring.

\- Add production-level alert notifications.

\- Deploy the application using Docker.

\- Integrate with manufacturing quality management systems.



\## Industry Applications



\- Manufacturing quality inspection

\- Industrial automation

\- Computer vision monitoring

\- Smart factories

\- Automated visual inspection systems



\## Author



\*\*Sankirth Rayapudi\*\*



Aspiring Data Scientist \& AI Engineer



Hyderabad, India



GitHub: https://github.com/sankirth08



\## License



This project is developed for educational and research purposes. Refer to the dataset provider's licensing conditions before redistributing dataset images or derived materials.

