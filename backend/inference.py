'''import torch
from PIL import Image
import torchvision.transforms as transforms
from model import SRResNet

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MODEL_PATH = "checkpoints/latest.pth"

model = SRResNet(scale=4).to(DEVICE)

model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
model.eval()

to_tensor = transforms.ToTensor()
to_pil = transforms.ToPILImage()

def upscale_image(image_path, output_path):
    img = Image.open(image_path).convert("RGB")
    lr = to_tensor(img).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        sr = model(lr).clamp(0, 1)

    sr_img = to_pil(sr.squeeze().cpu())
    sr_img.save(output_path)'''



import torch
from PIL import Image
import torchvision.transforms as transforms
from model import SRResNet

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MODEL_PATH = "checkpoints/latest.pth"

# Load checkpoint
checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)

model = SRResNet(scale=4)
model.load_state_dict(checkpoint["model"])  # ✅ CORRECT KEY
model.to(DEVICE)
model.eval()

to_tensor = transforms.ToTensor()
to_pil = transforms.ToPILImage()

def upscale_image(image_path, output_path):
    img = Image.open(image_path).convert("RGB")
    lr = to_tensor(img).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        sr = model(lr).clamp(0, 1)

    sr_img = to_pil(sr.squeeze(0).cpu())
    sr_img.save(output_path)

