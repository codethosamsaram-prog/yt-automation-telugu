"""RIFE v4 IFNet, standalone (only torch): used by ytauto/rife.py on the render runner and shipped as-is into the Kaggle
clip worker (gpu_worker/kaggle_kernel.py), which smooths every clip on the GPU right after making it.
Network = TensorForger/RIFE-safetensors interpolation_model.py (MIT, from hzwer/ECCV2022-RIFE, (c) Megvii), reviewed
2026-12-16, made device/dtype-agnostic. forward(x, scales): (4, 2, 1) = full quality; (8, 4, 2) = flow at half
resolution (~2-4x faster on CPU, output still full size).
"""

REPO = "TensorForger/RIFE-safetensors"


def load(device="cpu"):
    from huggingface_hub import hf_hub_download
    from safetensors.torch import load_file
    net = build()
    net.load_state_dict(load_file(hf_hub_download(REPO, "flownet.safetensors")))
    return net.eval().to(device)


def build():
    import torch
    import torch.nn as nn
    import torch.nn.functional as F

    def conv(i, o, k=3, s=1, p=1, d=1):
        return nn.Sequential(nn.Conv2d(i, o, k, s, p, d, bias=True), nn.PReLU(o))

    def up(x, s):
        return F.interpolate(x, scale_factor=s, mode="bilinear", align_corners=False, recompute_scale_factor=False)

    def warp(img, flow):
        n, _, h, w = flow.shape
        gx = torch.linspace(-1.0, 1.0, w, device=flow.device, dtype=flow.dtype).view(1, 1, 1, w).expand(n, -1, h, -1)
        gy = torch.linspace(-1.0, 1.0, h, device=flow.device, dtype=flow.dtype).view(1, 1, h, 1).expand(n, -1, -1, w)
        flow = torch.cat([flow[:, 0:1] / ((img.shape[3] - 1.0) / 2.0), flow[:, 1:2] / ((img.shape[2] - 1.0) / 2.0)], 1)
        g = (torch.cat([gx, gy], 1) + flow).permute(0, 2, 3, 1)
        return F.grid_sample(img, g, mode="bilinear", padding_mode="border", align_corners=True)

    class IFBlock(nn.Module):
        def __init__(self, cin, c=64):
            super().__init__()
            self.conv0 = nn.Sequential(conv(cin, c // 2, 3, 2, 1), conv(c // 2, c, 3, 2, 1))
            self.convblock0 = nn.Sequential(conv(c, c), conv(c, c))
            self.convblock1 = nn.Sequential(conv(c, c), conv(c, c))
            self.convblock2 = nn.Sequential(conv(c, c), conv(c, c))
            self.convblock3 = nn.Sequential(conv(c, c), conv(c, c))
            self.conv1 = nn.Sequential(nn.ConvTranspose2d(c, c // 2, 4, 2, 1), nn.PReLU(c // 2),
                                       nn.ConvTranspose2d(c // 2, 4, 4, 2, 1))
            self.conv2 = nn.Sequential(nn.ConvTranspose2d(c, c // 2, 4, 2, 1), nn.PReLU(c // 2),
                                       nn.ConvTranspose2d(c // 2, 1, 4, 2, 1))

        def forward(self, x, flow, scale=1):
            x = up(x, 1.0 / scale)
            flow = up(flow, 1.0 / scale) / scale
            feat = self.conv0(torch.cat((x, flow), 1))
            feat = self.convblock0(feat) + feat
            feat = self.convblock1(feat) + feat
            feat = self.convblock2(feat) + feat
            feat = self.convblock3(feat) + feat
            return up(self.conv1(feat), scale) * scale, up(self.conv2(feat), scale)

    class IFNet(nn.Module):
        def __init__(self):
            super().__init__()
            self.block0 = IFBlock(7 + 4, c=90)
            self.block1 = IFBlock(7 + 4, c=90)
            self.block2 = IFBlock(7 + 4, c=90)
            self.block_tea = IFBlock(10 + 4, c=90)   # training-only teacher; kept so the weights load strictly

        def forward(self, x, scales=(4, 2, 1)):
            img0, img1 = x[:, :3], x[:, 3:]
            flow = x[:, :4] * 0
            mask = x[:, :1] * 0
            w0, w1 = img0, img1
            for blk, scale in zip((self.block0, self.block1, self.block2), scales):
                f0, m0 = blk(torch.cat((w0, w1, mask), 1), flow, scale=scale)
                f1, m1 = blk(torch.cat((w1, w0, -mask), 1), torch.cat((flow[:, 2:4], flow[:, :2]), 1), scale=scale)
                flow = flow + (f0 + torch.cat((f1[:, 2:4], f1[:, :2]), 1)) / 2
                mask = mask + (m0 - m1) / 2
                w0, w1 = warp(img0, flow[:, :2]), warp(img1, flow[:, 2:4])
            m = torch.sigmoid(mask)
            return w0 * m + w1 * (1 - m)

    return IFNet()
