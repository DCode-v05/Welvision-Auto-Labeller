"""
Configuration file for WelVision YOLO Data Labeller
Modify these settings according to your environment
"""

import os


DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'welvision_db',
    'port': 3306
}

APP_CONFIG = {
    'title': 'WelVision Data Labeller',
    'geometry': '1400x900',
    'bg_color': '#0a2158',
    'version': 'v2.0'
}

FILE_CONFIG = {
    'supported_formats': [
        ('Image files', '*.jpg *.jpeg *.png *.bmp *.tiff *.tif'),
        ('JPEG files', '*.jpg *.jpeg'),
        ('PNG files', '*.png'),
        ('BMP files', '*.bmp'),
        ('TIFF files', '*.tiff *.tif'),
        ('All files', '*.*')
    ],
    'dataset_base_path': f'C:\\Users\\{os.getlogin()}\\Desktop\\Datasets',
    'max_preview_size': (800, 600)
}

YOLO_CONFIG = {
    'confidence_threshold': 0.25,
    'iou_threshold': 0.45,
    'max_detections': 1000,
    'device': 'auto',
    'device_fallback': True,
    'memory_fraction': 0.9,
    'verbose_device_info': True,
}
