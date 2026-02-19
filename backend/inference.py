# '''import torch
# from PIL import Image
# import torchvision.transforms as transforms
# from model import SRResNet

# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# MODEL_PATH = "checkpoints/latest.pth"

# model = SRResNet(scale=4).to(DEVICE)

# model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
# model.eval()

# to_tensor = transforms.ToTensor()
# to_pil = transforms.ToPILImage()

# def upscale_image(image_path, output_path):
#     img = Image.open(image_path).convert("RGB")
#     lr = to_tensor(img).unsqueeze(0).to(DEVICE)

#     with torch.no_grad():
#         sr = model(lr).clamp(0, 1)

#     sr_img = to_pil(sr.squeeze().cpu())
#     sr_img.save(output_path)'''



# import torch
# from PIL import Image
# import torchvision.transforms as transforms
# from model import SRResNet

# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# MODEL_PATH = "checkpoints/latest.pth"

# # Load checkpoint
# checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)

# model = SRResNet(scale=4)
# model.load_state_dict(checkpoint["model"])  # ✅ CORRECT KEY
# model.to(DEVICE)
# model.eval()

# to_tensor = transforms.ToTensor()
# to_pil = transforms.ToPILImage()

# def upscale_image(image_path, output_path):
#     img = Image.open(image_path).convert("RGB")
#     lr = to_tensor(img).unsqueeze(0).to(DEVICE)

#     with torch.no_grad():
#         sr = model(lr).clamp(0, 1)

#     sr_img = to_pil(sr.squeeze(0).cpu())
#     sr_img.save(output_path)


import torch
import cv2
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import torchvision.transforms as transforms
from model import SRResNet

# Device Configuration
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MODEL_PATH = "checkpoints/latest.pth"

# Load Model Checkpoint
checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)
model = SRResNet(scale=4).to(DEVICE)

# If checkpoint stored as {"model": state_dict}
if "model" in checkpoint:
    model.load_state_dict(checkpoint["model"])
else:
    model.load_state_dict(checkpoint)
model.eval()

# Transforms
to_tensor = transforms.ToTensor()
to_pil = transforms.ToPILImage()

# Upscale Function
def upscale_image(image_path, output_path):
    #Load Image
    img = Image.open(image_path).convert("RGB")
    #Denoise (OpenCV)
    img_np = np.array(img)
    img_np = cv2.fastNlMeansDenoisingColored(
        img_np,
        None,
        h=10,
        hColor=10,
        templateWindowSize=7,
        searchWindowSize=21
    )
    img = Image.fromarray(img_np)
    #Bicubic Pre-Upscale (2×)
    w, h = img.size
    img = img.resize((w * 2, h * 2), Image.BICUBIC)
    #Convert to Tensor
    lr = to_tensor(img).unsqueeze(0).to(DEVICE)
    #Super Resolution Inference
    with torch.no_grad():
        sr = model(lr).clamp(0, 1)
    sr_img = to_pil(sr.squeeze(0).cpu())
    #Sharpen Enhancement
    sharp_enhancer = ImageEnhance.Sharpness(sr_img)
    sr_img = sharp_enhancer.enhance(1.8)
    #Contrast Enhancement
    contrast_enhancer = ImageEnhance.Contrast(sr_img)
    sr_img = contrast_enhancer.enhance(1.2)
    sr_img = sr_img.filter(ImageFilter.SHARPEN)
    sr_img.save(output_path)
    print(f"✅ Enhanced image saved at: {output_path}")
