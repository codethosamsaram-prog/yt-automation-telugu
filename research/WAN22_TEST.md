# Wan2.2-TI2V-5B vs our Wan2.1-VACE-1.3B (2026-12-18, Modal L40S, job ramappa/d16bf9e3c961a0c4: brick dropped in water)

| | Wan2.1-VACE-1.3B (ours) | Wan2.2-TI2V-5B (Wan-Video/Wan2.2, Apache-2.0) |
|---|---|---|
| time on L40S | 89 s gen (+RIFE +Real-ESRGAN) | 252 s gen (40 steps, 85 frames 1280x704) |
| cost a clip | ~$0.064 (~Rs 5.5) | ~$0.22 (~Rs 19) |
| story fit | splash, then the brick floats = the narration | a drip from above, the brick barely splashes |
| first frame | starts on the board's still (VACE) | test ran text-only (job image not passed) |
| look | good | more cinematic framing |

Decision: keep Wan2.1-VACE-1.3B for all clips (3.5x cheaper, follows the narration and the board's own first
frame). Wan2.2 needs `enable_model_cpu_offload()` + `vae.enable_tiling()` on 48 GB (first try OOMed).
Possible later use: a few hero clips if the Modal budget has room at month end. Script: research/modal_wan22_test.py.
