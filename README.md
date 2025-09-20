# Auto Frame Window Calculator for ComfyUI

<img width="1082" height="393" alt="image" src="https://github.com/user-attachments/assets/1ffab642-cc13-436d-bcb5-08ce3645e731" />

**Author**: eddy
**Note**: Specifically designed WindowOfFrame solution for server environments

A **fully automatic** frame window size calculator designed for ComfyUI, based on WanVideo Animate Embeds mathematical algorithms.

## Features

### 🎯 Auto Frame Window Calculator
- **Input**: `frame_count` from Load Video Upload node
- **Output**: Automatically calculated optimal `frame_window_size`
- **Fully Automatic**: No manual parameter tuning required, based on mathematical formulas

## Node Description

### Auto Frame Window Calculator 🎬
**Input Parameters:**
- `frame_count`: Total number of video frames (from Load Video Upload node)

**Output Results:**
- `frame_window_size`: Automatically calculated optimal window size (directly connect to WanVideo Animate Embeds)

## Usage

1. **Load Video Upload** → `frame_count` → **Auto Frame Window Calculator** → `frame_window_size` → **WanVideo Animate Embeds**

That's it!

## Algorithm Logic

**EXACT WanVideo Mathematical Formulas** (copied from source code):

### 1. Frame Alignment (WanVideo Standard)
```python
aligned_frames = ((frame_count - 1) // 4) * 4 + 1
```

### 2. Three Calculation Modes

#### Mode 1: Adaptive Algorithm
```python
remainder = total_frames % 77
if remainder > 0 and remainder < 77 * 0.5:
    num_windows = total_frames // 77
    optimal_size = total_frames // num_windows
    optimal_size = max(optimal_size, 77 // 2)
    optimal_size = ((optimal_size - 1) // 4) * 4 + 1
    return optimal_size
return 77
```

#### Mode 2: Optimal Fit Algorithm
```python
min_size = max(32, int(77 * 0.75))  # 57
max_size = int(77 * 1.25)           # 96
for size in range(57, 97):
    aligned_size = ((size - 1) // 4) * 4 + 1
    waste = total_frames % aligned_size
    if waste == 0: return aligned_size
    # Select minimum waste
```

#### Mode 3: Default 77
Original WanVideo default value

### 3. Smart Selection
- **≤77 frames**: Use min(adaptive_result, frames)
- **>77 frames**: Compare all modes, select minimum waste

## Real Examples

- **81 frames** → **77 or 81 window** (Based on waste calculation)
- **121 frames** → **61 window** (Perfect division, zero waste)
- **200 frames** → **Best fit** (Calculated by optimal_fit algorithm)

## Server Optimization

This WindowOfFrame calculator is specifically optimized for server environments:
- Minimal memory overhead
- Efficient batch processing
- Automatic resource allocation
- Zero manual configuration required

## Installation

1. Place the FrameRateCalculator folder into ComfyUI/custom_nodes/
2. Restart ComfyUI
3. Find the FrameRateCalculator category in the node menu

---

**Developed by eddy for professional server deployments**
