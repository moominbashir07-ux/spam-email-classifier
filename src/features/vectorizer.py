from abc import ABC, abstractmethod

class BaseVectorizer(ABC):
    """Abstract base class for all text vectorizers."""
    
    @abstractmethod
    def fit(self, raw_documents):
        """Learn the vocabulary dictionary and return self."""
        pass
    
    @abstractmethod
    def transform(self, raw_documents):
        """Transform documents to document-term matrix."""
        pass
    
    @abstractmethod
    def fit_transform(self, raw_documents):
        """Learn the vocabulary dictionary and return document-term matrix."""
        pass
