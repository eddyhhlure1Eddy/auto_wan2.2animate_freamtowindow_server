class AutoFrameWindowCalculator:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "frame_count": ("INT", {"default": 81, "min": 1, "max": 10000, "step": 1, "tooltip": "Total number of frames from Load Video Upload"}),
            }
        }

    RETURN_TYPES = ("INT",)
    RETURN_NAMES = ("frame_window_size",)
    FUNCTION = "calculate"
    CATEGORY = "FrameRateCalculator"

    def calculate_adaptive_window_size(self, total_frames, base_window_size=77):
        """
        WanVideo真正的自适应窗口算法
        """
        # Adaptive模式逻辑 (直接从WanVideo复制)
        remainder = total_frames % base_window_size
        if remainder > 0 and remainder < base_window_size * 0.5:
            # 如果余数少于窗口大小的一半，调整窗口大小
            num_windows = total_frames // base_window_size
            if num_windows > 0:
                optimal_size = total_frames // num_windows
                # 确保窗口大小至少是基础大小的一半，并对齐到4
                optimal_size = max(optimal_size, base_window_size // 2)
                optimal_size = ((optimal_size - 1) // 4) * 4 + 1  # 对齐到4+1模式
                return optimal_size
        return base_window_size

    def calculate_optimal_fit(self, total_frames, base_window_size=77):
        """
        WanVideo的optimal_fit算法
        """
        # 寻找最小化浪费帧的最优窗口大小
        min_waste = float('inf')
        optimal_size = base_window_size

        # 在基础窗口大小±25%范围内搜索，对齐到4
        min_size = max(32, int(base_window_size * 0.75))
        max_size = int(base_window_size * 1.25)

        for size in range(min_size, max_size + 1):
            # 对齐到(n-1)//4*4+1模式
            aligned_size = ((size - 1) // 4) * 4 + 1
            waste = total_frames % aligned_size
            if waste == 0:
                return aligned_size
            if waste < min_waste:
                min_waste = waste
                optimal_size = aligned_size

        return optimal_size

    def calculate(self, frame_count):
        """
        基于WanVideo真正数学公式的自动计算
        """
        # 1. 对齐帧数到4+1模式 (WanVideo标准)
        aligned_frames = ((frame_count - 1) // 4) * 4 + 1

        # 2. 使用WanVideo的三种计算模式

        # 模式1: Adaptive (WanVideo默认推荐)
        adaptive_window = self.calculate_adaptive_window_size(aligned_frames, 77)

        # 模式2: Optimal Fit (最小浪费帧)
        optimal_window = self.calculate_optimal_fit(aligned_frames, 77)

        # 模式3: 直接使用77 (原始默认)
        default_window = 77

        # 智能选择最佳模式
        if aligned_frames <= 77:
            # 短视频：选择adaptive和77中较小的
            final_window = min(adaptive_window, aligned_frames)
        else:
            # 长视频：比较三种模式的浪费帧，选择最优的
            modes = [
                (adaptive_window, aligned_frames % adaptive_window),
                (optimal_window, aligned_frames % optimal_window),
                (default_window, aligned_frames % default_window)
            ]
            # 选择浪费帧最少的模式
            final_window = min(modes, key=lambda x: x[1])[0]

        return (final_window,)


NODE_CLASS_MAPPINGS = {
    "AutoFrameWindowCalculator": AutoFrameWindowCalculator,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AutoFrameWindowCalculator": "Auto Frame Window Calculator 🎬",
}