import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Dict, Any
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ExploratoryDataAnalysis:
    """
    Performs EDA on the dataset and generates visualizations.
    """
    def __init__(self, output_dir: str = "reports/figures"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def analyze(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Calculates descriptive statistics and metadata about the dataset.
        """
        logger.info("Starting exploratory data analysis.")
        
        df = df.copy()
        df['message_length'] = df['message'].astype(str).apply(len)
        df['word_count'] = df['message'].astype(str).apply(lambda x: len(x.split()))
        
        stats = {
            "dimensions": df.shape,
            "class_distribution": df['label'].value_counts().to_dict() if 'label' in df.columns else {},
            "missing_values": df.isnull().sum().to_dict(),
            "duplicates": int(df.duplicated().sum()),
            "avg_length": float(df['message_length'].mean()),
            "median_length": float(df['message_length'].median()),
            "max_length": int(df['message_length'].max()),
            "min_length": int(df['message_length'].min()),
        }
        
        logger.info(f"EDA statistics calculated: {stats}")
        return stats
        
    def plot_class_distribution(self, df: pd.DataFrame):
        """Generates and saves a bar chart of class distribution."""
        plt.figure(figsize=(8, 5))
        sns.countplot(data=df, x='label', palette='viridis')
        plt.title('Class Distribution (Spam vs Ham)')
        plt.savefig(self.output_dir / "class_distribution.png")
        plt.close()
        logger.info("Saved class_distribution.png")

    def plot_message_length_distribution(self, df: pd.DataFrame):
        """Generates and saves a histogram of message lengths by class."""
        if 'message_length' not in df.columns:
            df['message_length'] = df['message'].astype(str).apply(len)
            
        plt.figure(figsize=(10, 6))
        sns.histplot(data=df, x='message_length', hue='label', bins=50, kde=True)
        plt.title('Message Length Distribution')
        plt.savefig(self.output_dir / "message_length_dist.png")
        plt.close()
        logger.info("Saved message_length_dist.png")
