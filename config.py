# config.py
"""
Configuration settings for Mental Health Analysis System
"""

import os
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Config:
    # Paths
    BASE_DIR: str = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR: str = os.path.join(BASE_DIR, 'data')
    RAW_VIDEO_DIR: str = os.path.join(DATA_DIR, 'raw_videos')
    PROCESSED_AUDIO_DIR: str = os.path.join(DATA_DIR, 'processed_audio')
    TRANSCRIPT_DIR: str = os.path.join(DATA_DIR, 'transcripts')
    FEATURES_DIR: str = os.path.join(DATA_DIR, 'features')
    MODEL_DIR: str = os.path.join(BASE_DIR, 'models', 'saved_models')
    RESULTS_DIR: str = os.path.join(BASE_DIR, 'results')
    
    # Audio settings
    SAMPLE_RATE: int = 22050
    N_MFCC: int = 13
    N_MELS: int = 128
    HOP_LENGTH: int = 512
    
    # Mental Health Categories
    MENTAL_HEALTH_LABELS: List[str] = None
    
    # Model Parameters
    RANDOM_STATE: int = 42
    TEST_SIZE: float = 0.2
    CV_FOLDS: int = 5
    
    # Feature Fusion
    FUSION_TYPE: str = 'hybrid'  # 'early', 'late', 'hybrid'
    
    def __post_init__(self):
        self.MENTAL_HEALTH_LABELS = [
            'Normal',
            'Stress',
            'Anxiety', 
            'Depression',
            'Anger',
            'Positive/Happy'
        ]
        
        # Create directories
        for dir_path in [self.RAW_VIDEO_DIR, self.PROCESSED_AUDIO_DIR,
                         self.TRANSCRIPT_DIR, self.FEATURES_DIR,
                         self.MODEL_DIR, self.RESULTS_DIR]:
            os.makedirs(dir_path, exist_ok=True)

config = Config()