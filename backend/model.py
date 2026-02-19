# '''import torch
# import torch.nn as nn

# class ResidualBlock(nn.Module):
#     def __init__(self, channels):
#         super().__init__()
#         self.block = nn.Sequential(
#             nn.Conv2d(channels, channels, 3, padding=1),
#             nn.BatchNorm2d(channels),
#             nn.PReLU(),
#             nn.Conv2d(channels, channels, 3, padding=1),
#             nn.BatchNorm2d(channels),
#         )

#     def forward(self, x):
#         return x + self.block(x)


# class UpsampleBlock(nn.Module):
#     def __init__(self, channels, scale):
#         super().__init__()
#         self.block = nn.Sequential(
#             nn.Conv2d(channels, channels * scale * scale, 3, padding=1),
#             nn.PixelShuffle(scale),
#             nn.PReLU()
#         )

#     def forward(self, x):
#         return self.block(x)


# class SRResNet(nn.Module):
#     def __init__(self, scale=4):
#         super().__init__()

#         self.conv1 = nn.Sequential(
#             nn.Conv2d(3, 64, 9, padding=4),
#             nn.PReLU()
#         )

#         self.residuals = nn.Sequential(
#             *[ResidualBlock(64) for _ in range(16)]
#         )

#         self.conv2 = nn.Sequential(
#             nn.Conv2d(64, 64, 3, padding=1),
#             nn.BatchNorm2d(64)
#         )

#         self.upsample = nn.Sequential(
#             UpsampleBlock(64, 2),
#             UpsampleBlock(64, 2)
#         )

#         self.conv3 = nn.Conv2d(64, 3, 9, padding=4)

#     def forward(self, x):
#         residual = self.conv1(x)
#         x = self.residuals(residual)
#         x = self.conv2(x) + residual
#         x = self.upsample(x)
#         return self.conv3(x)'''



# import torch
# import torch.nn as nn

# class ResidualBlock(nn.Module):
#     def __init__(self, channels=64):
#         super().__init__()
#         self.block = nn.Sequential(
#             nn.Conv2d(channels, channels, 3, 1, 1),
#             nn.ReLU(inplace=True),
#             nn.Conv2d(channels, channels, 3, 1, 1)
#         )

#     def forward(self, x):
#         return x + self.block(x)


# class SRResNet(nn.Module):
#     def __init__(self, scale=4, num_blocks=16, channels=64):
#         super().__init__()

#         self.entry = nn.Conv2d(3, channels, 9, 1, 4)

#         self.residuals = nn.Sequential(
#             *[ResidualBlock(channels) for _ in range(num_blocks)]
#         )

#         self.mid = nn.Conv2d(channels, channels, 3, 1, 1)

#         self.upsample = nn.Sequential(
#             nn.Conv2d(channels, channels * (scale ** 2), 3, 1, 1),
#             nn.PixelShuffle(scale),
#             nn.ReLU(inplace=True)
#         )

#         self.exit = nn.Conv2d(channels, 3, 9, 1, 4)

#     def forward(self, x):
#         x0 = self.entry(x)
#         x = self.residuals(x0)
#         x = self.mid(x)
#         x = x + x0
#         x = self.upsample(x)
#         return self.exit(x)

import torch
import torch.nn as nn
# Residual Block
class ResidualBlock(nn.Module):
    def __init__(self, channels=64):
        super().__init__()
        self.block = nn.Sequential(
            nn.Conv2d(channels, channels, 3, 1, 1),
            nn.ReLU(inplace=True),
            nn.Conv2d(channels, channels, 3, 1, 1)
        )

    def forward(self, x):
        return x + self.block(x)
# SRResNet
class SRResNet(nn.Module):
    def __init__(self, scale=4, num_blocks=16, channels=64):
        super().__init__()
        # Entry layer
        self.entry = nn.Conv2d(3, channels, 9, 1, 4)
        # Residual blocks
        self.residuals = nn.Sequential(
            *[ResidualBlock(channels) for _ in range(num_blocks)]
        )
        # Middle conv
        self.mid = nn.Conv2d(channels, channels, 3, 1, 1)
        # Upsampling
        self.upsample = nn.Sequential(
            nn.Conv2d(channels, channels * (scale ** 2), 3, 1, 1),
            nn.PixelShuffle(scale),
            nn.ReLU(inplace=True)
        )
        # Exit layer
        self.exit = nn.Conv2d(channels, 3, 9, 1, 4)
    def forward(self, x):
        x0 = self.entry(x)
        x = self.residuals(x0)
        x = self.mid(x)
        x = x + x0
        x = self.upsample(x)
        x = self.exit(x)
        return x



