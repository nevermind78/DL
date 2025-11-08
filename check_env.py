import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

import torch
import tensorflow as tf

print("🎯 ENVIRONNEMENT DOCKER UNIVERSEL")
print("=" * 40)
print(f"PyTorch: {torch.__version__}")
print(f"TensorFlow: {tf.__version__}")
print(f"GPU PyTorch: {torch.cuda.is_available()}")
print(f"GPU TensorFlow: {len(tf.config.list_physical_devices('GPU')) > 0}")

if torch.cuda.is_available():
    print(f"Device: {torch.cuda.get_device_name(0)}")
    print("✅ Mode: GPU activé - Performances maximales")
else:
    print("✅ Mode: CPU - Stable et fonctionnel")

print("🚀 Prêt pour l'entraînement CNN!")