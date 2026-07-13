import json
from pathlib import Path
from src.utils.logger import get_logger

logger = get_logger(__name__)

class FeatureStatistics:
    """Calculates and exports statistics on the document-term matrix."""
    
    @staticmethod
    def calculate_stats(X, vocabulary_manager=None) -> dict:
        """
        Computes sparsity, feature count, document count.
        
        Args:
            X (scipy.sparse matrix): The document-term matrix.
            vocabulary_manager (VocabularyManager, optional): The vocabulary manager.
            
        Returns:
            dict: The computed statistics.
        """
        # X is typically a sparse matrix
        num_docs = X.shape[0]
        num_features = X.shape[1]
        
        sparsity = 1.0 - (X.nnz / (num_docs * num_features)) if num_features > 0 and num_docs > 0 else 0
        avg_features = X.nnz / num_docs if num_docs > 0 else 0
        
        stats = {
            "num_documents": num_docs,
            "num_features": num_features,
            "sparsity": float(sparsity),
            "avg_features_per_document": float(avg_features)
        }
        
        if vocabulary_manager and vocabulary_manager.vocabulary:
            stats["vocab_size"] = len(vocabulary_manager.vocabulary)
            
        logger.info(f"Calculated feature stats: {stats}")
        return stats

    @staticmethod
    def export_report(stats: dict, output_path: str):
        """Exports statistics to a JSON report."""
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=4)
        logger.info(f"Feature statistics exported to {output_path}")
