"""
Django Query Analyzer - Automatic query performance logging
"""
from .analyzers import QueryAnalyzer
from .loggers import QueryLogger

__version__ = '0.0.1'

default_app_config = 'querylizer.apps.QueryAnalyzerConfig'


__all__ = ['QueryAnalyzer', 'QueryLogger']
