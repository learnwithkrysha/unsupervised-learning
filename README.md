# 🏙️ India City AQI Clustering Dashboard

A comprehensive unsupervised machine learning project that performs clustering on Indian cities based on their Air Quality Index (AQI) values. This project offers both a standalone machine learning model and a complete Streamlit web application with interactive visualizations. The system automatically categorizes cities into different air quality groups using K-Means clustering.

## 🌟 Features

### � Core Machine Learning Features

- **🤖 K-Means Clustering**: Groups cities based on AQI similarity
- **📈 Data Preprocessing**: StandardScaler for feature normalization
- **🎯 Smart Categorization**: Automatic AQI category assignment (Excellent, Good, Moderate, Poor)
- **⚙️ Flexible Clustering**: Configurable number of clusters (2-4)
- **� Reproducible Results**: Fixed random state for consistent outputs

### 🖥️ Web Application Features

- **📤 CSV File Upload**: Upload your own dataset with city AQI information
- **�📊 Interactive Visualizations**:
  - Bar chart showing AQI levels by city
  - Scatter plot displaying clustering results
  - Geographic map visualization with city locations
- **🎛️ Real-time Controls**: Adjust clustering parameters via sidebar
- **📋 Data Table**: View detailed clustered data
- **📌 Summary Metrics**: Category-wise city counts

## 🗂️ Project Structure

```
unsupervised-learning/
├── app/
│   └── airqualityfinalapp.py    # Main Streamlit application
├── data/
│   └── india_city_aqi_clustered_agg.csv    # Sample dataset
├── requirements.txt             # Python dependencies
└── README.md                   # Project documentation
```

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/learnwithkrysha/unsupervised-learning.git
   cd unsupervised-learning
   ```

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

This project offers two main use cases depending on your needs:

### 🎯 Use Case 1: Machine Learning Model Only

If you want to use just the clustering model without the web interface:

```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Load your data
df = pd.read_csv('your_data.csv')

# Preprocessing
scaler = StandardScaler()
df_scaled = scaler.fit_transform(df[['AQI']])

# Clustering
kmeans = KMeans(n_clusters=3, random_state=42)
df['Cluster'] = kmeans.fit_predict(df_scaled)

# Map clusters to categories
cluster_order = df.groupby('Cluster')['AQI'].mean().sort_values().index
category_labels = ['Excellent', 'Good', 'Moderate']
cluster_to_category = {cluster: category_labels[i] for i, cluster in enumerate(cluster_order)}
df['AQI_Category'] = df['Cluster'].map(cluster_to_category)

print(df[['City', 'AQI', 'AQI_Category']])
```

### 🖥️ Use Case 2: Complete Web Application

For the full interactive dashboard experience:

1. **Run the Streamlit application**:

   ```bash
   streamlit run app/airqualityfinalapp.py
   ```

2. **Open your web browser** and navigate to `http://localhost:8501`

3. **Upload a CSV file** with the following required columns:

   - `City`: Name of the city
   - `AQI`: Air Quality Index value
   - `Latitude`: Geographic latitude
   - `Longitude`: Geographic longitude

4. **Adjust settings** using the sidebar controls:

   - Set the number of clusters (2-4)

5. **Explore the results** through various visualizations and the data table

## 📊 Sample Data Format

Your CSV file should follow this format:

```csv
City,AQI,Latitude,Longitude
Delhi,320,28.6139,77.209
Mumbai,180,19.076,72.8777
Bangalore,85,12.9716,77.5946
Chennai,95,13.0827,80.2707
```

## 🧠 How It Works

### Machine Learning Approach

1. **Data Preprocessing**:

   - Standardizes AQI values using `StandardScaler`
   - Prepares data for clustering algorithm

2. **K-Means Clustering**:

   - Groups cities based on similar AQI values
   - Uses configurable number of clusters (2-4)
   - Random state set to 42 for reproducible results

3. **Category Mapping**:
   - Automatically assigns meaningful labels based on cluster mean AQI values
   - Categories: Excellent → Good → Moderate → Poor

### Color Coding

- 🟢 **Excellent**: #66bd63 (Light Green)
- 🟡 **Good**: #1a9850 (Green)
- 🟠 **Moderate**: #fee08b (Yellow)
- 🔴 **Poor**: #d73027 (Red)

## 📦 Dependencies

- **streamlit**: Web application framework
- **pandas**: Data manipulation and analysis
- **scikit-learn**: Machine learning library (K-Means, StandardScaler)
- **plotly**: Interactive plotting library
- **numpy**: Numerical computing
- **matplotlib**: Additional plotting capabilities
- **seaborn**: Statistical data visualization
- **jupyter**: Jupyter notebook support
- **joblib**: Efficient serialization of numpy arrays

## 🎨 Visualizations

1. **📌 AQI Category Summary**: Metric cards showing city counts per category
2. **🌫️ Bar Chart**: AQI levels by city with color-coded categories
3. **📍 Scatter Plot**: Clustering results visualization
4. **🗺️ Geographic Map**: Interactive map showing city locations and AQI levels
5. **📄 Data Table**: Complete dataset with cluster assignments

## 🤝 Contributing

1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit your changes (`git commit -am 'Add new feature'`)
5. Push to the branch (`git push origin feature/improvement`)
6. Create a Pull Request

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

## 🔗 Links

- **Repository**: [github.com/learnwithkrysha/unsupervised-learning](https://github.com/learnwithkrysha/unsupervised-learning)
- **Streamlit Documentation**: [docs.streamlit.io](https://docs.streamlit.io)
- **Scikit-learn**: [scikit-learn.org](https://scikit-learn.org)

## 📧 Support

If you encounter any issues or have questions, please:

1. Check the existing issues on GitHub
2. Create a new issue with a detailed description
3. Include sample data and error messages if applicable

---

**Made with ❤️ for air quality awareness and data science education**
