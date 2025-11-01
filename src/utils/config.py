import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
RAW_DIR = os.path.join(DATA_DIR, 'raw')
PROCESSED_DIR = os.path.join(DATA_DIR, 'processed')
EMBED_DIR = os.path.join(DATA_DIR, 'embeddings')
REPORT_DIR = os.path.join(BASE_DIR, 'reports')
FIGURE_DIR = os.path.join(REPORT_DIR, 'figures')