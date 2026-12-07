# Interactive terrain, GPU physics and neural surrogates

Research and implementation links; not a claim of tested game integration.

## GPU and hybrid simulation
- [Godot RenderingDevice](https://docs.godotengine.org/en/stable/classes/class_renderingdevice.html), [compute shaders](https://docs.godotengine.org/en/stable/tutorials/shaders/compute_shaders.html): distinguish global vs local devices, async readback latency and resource ownership. Independent Vulkan device handles cannot be shared without supported interop.
- [Nebula](https://github.com/20niship/nebula): audit solver, license, portability, contact and mass before use.
- [Servin et al.](https://doi.org/10.1186/s40323-021-00196-3): active/resting soil and multiscale earthmoving, failure regions and aggregate contact.
- [Wang et al. 2020](https://sites.google.com/view/siggraph2020-multigpu): G2P2G fusion, reduced launch and memory traffic. [Claymore documentation](https://claymore.readthedocs.io/en/latest/overview.html): research implementation, not a drop-in Vulkan port.
- [Adobe multiscale rendering](https://research.adobe.com/publication/real-time-multiscale-rendering-of-dense-dynamic-stackings/): visual representation at multiple scales.

## Pretrained neural physics
- [GIOROM source](https://github.com/HrishikeshVish/GIOROM), [sand3d-long weights](https://huggingface.co/hrishivish23/giorom-3d-t-sand3d-long), [paper](https://arxiv.org/abs/2407.03925): MIT-tagged model card, 3k reduced samples vs 32k reference, time-stepper weights only; dense reconstruction weights not provided by that model repo. Moving-tool conditioning, unseen interactions, code/data licenses and actual inference latency remain to be verified.
- [ONNX Runtime](https://onnxruntime.ai/docs/): evaluate supported operations, export and execution providers rather than assume portability; prefer a classic fallback. No training necessary for first inference test.

## Workflow
Use [Godot](engines/godot.md), [Scenario](engines/godot-scenario.md), [core physics/rendering/performance skills](core.md) and [Superpowers](../development/superpowers.md). Pin baseline and hardware, profile GPU compute, CPU reconstruction, sync and upload separately; compare 1% low/P99, sim/wall time, mass conservation and visual fidelity. Never treat decorative grains as physical samples. Validate licensing of code, model weights and datasets separately before distribution. For human-scale digging compare free-motion contact, load retention and realistic force with video references. Do not train a model or build a large dataset without explicit approval.
