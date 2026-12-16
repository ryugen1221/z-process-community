# AI models and algorithms

[← Development index](../../EN.md) · 2026-12-16

## Available in 1.7.0

Core includes masks, curves and basic denoising. The optional pack adds SCUNet and SwinIR. SCUNet output was verified.

## In development or awaiting verification

Shared computations have isolated tests. Reusing local background estimation is under review. No merge yet.

## Goals

Compare detail loss across subjects and retain subject-specific masks and parameters.

## Explore use cases

These examples share the parent package.

[Denoising and upscaling](#case-1) · [Masks and local adjustments](#case-2)

<a name="case-1"></a>

### Denoising and upscaling

Use the same crop and exposure for a high-ISO photo. Compare basic and model denoising, then inspect fine lines after upscaling.

<a name="case-2"></a>

### Masks and local adjustments

Restrict the edit with a mask. Compare edges and pixels outside the selection before sharing an algorithm across subjects.
