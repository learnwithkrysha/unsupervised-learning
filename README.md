# 🏙️ India City AQI Clustering Dashboard

A Streamlit web application that performs unsupervised machine learning clustering on Indian cities based on their Air Quality Index (AQI) values. The app automatically categorizes cities into different air quality groups and provides interactive visualizations to explore the data.

## 🌟 Features

- **📤 CSV File Upload**: Upload your own dataset with city AQI information
- **🤖 Automatic Clustering**: Uses K-Means clustering to group cities by air quality
- **🎯 Smart Categorization**: Automatically assigns AQI categories (Excellent, Good, Moderate, Poor)
- **📊 Interactive Visualizations**:
  - Bar chart showing AQI levels by city
  - Scatter plot displaying clustering results
  - Geographic map visualization with city locations
- **⚙️ Customizable Controls**: Adjust the number of clusters (2-4)
- **📋 Data Table**: View detailed clustered data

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
