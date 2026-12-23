# Primary-source verification notes — 2026-12-23

This file records selected corrections made after checking official project sources. It does not imply every catalog record has been reviewed.

## Motus
- Official repository: https://github.com/thu-ml/Motus
- Repository README update history states initial release of pretrained checkpoints and training code on 2025-12-16.
- Repository declares Apache-2.0.
- Later README updates list inference/data-format support through 2025-12-27.
- The CVPR 2026 paper date and the initial public code/checkpoint release date are different events.
- Third-party model components and datasets retain their own terms.

## RynnBrain 1.1
- Official repository: https://github.com/alibaba-damo-academy/RynnBrain
- Official News section records release of 1.1, technical report, and 2B/9B/122B-A10B checkpoints on 2026-07-16.
- Repository declares Apache-2.0; individual model-hosting cards should still be checked for artifact-specific conditions.

## LightNav-0.5 Flash
- Official announcement: https://www.lightorigins.cn/news/lightnav-0.5-flash
- Published 2026-12-22.
- The page reports 0.8B parameters, benchmark results and client throughput on named Jetson devices.
- It directs users to contact the vendor for trial access; the announcement does not establish public source-code or checkpoint availability.
- Catalog it as restricted/commercial access unless a public license and downloadable artifacts are independently confirmed.

## GR00T N1.7
- Official repository: https://github.com/NVIDIA/Isaac-GR00T
- The repository README now identifies N1.7 as General Availability and lists pretrained weights, reference code, fine-tuning/inference, and benchmark materials.
- Code license: Apache 2.0. Model weights: NVIDIA Open Model License.
- The repository describes commercial use under the model license; review the full NVIDIA Open Model License and its restrictions before a specific deployment.
- Do not collapse code and model-weight licenses into a single “open-source” label.

## GitHub README design and rendering
- Use repository-relative links and image paths so they work in the repository and in forks.
- Use tables only for genuinely comparative/tabular content; keep navigation as simple links/lists where possible.
- Keep the README concise enough to scan, with detailed analysis delegated to linked pages.

## HY-VLA-0.5
- Official model card: https://huggingface.co/tencent/Hy-Embodied-0.5-VLA-UMI
- Official dataset card: https://huggingface.co/datasets/tencent/Hy-Embodied-0.5-VLA-Data
- Official code repository: https://github.com/Tencent-Hunyuan/HY-Embodied
- Tencent's repository update records the HY-VLA-0.5 release on 2026-06-15 with code, UMI-trained weights, and data references.
- Keep model, code, and dataset licenses as separate checks.
