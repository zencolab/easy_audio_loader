import os
import torchaudio
import folder_paths

class EasyLoadAudio:
    @classmethod
    def INPUT_TYPES(s):
        # 1. 获取 ComfyUI 官方标准的 input 文件夹路径
        input_dir = folder_paths.get_input_directory()
        
        # 2. 扫描里面的文件（防止报错，如果没有文件先给个空列表）
        if not os.path.exists(input_dir):
            os.makedirs(input_dir)
        files = [f for f in os.listdir(input_dir) if f.lower().endswith(('.wav', '.mp3', '.ogg', '.flac', '.m4a'))]
        
        return {
            "required": {
                # 3. 核心魔法： {"audio_upload": True} 强制命令前端必须生成上传按钮！
                "audio_file": (sorted(files) if files else ["none_yet"], {"audio_upload": True}),
            },
        }

    RETURN_TYPES = ("AUDIO",)
    RETURN_NAMES = ("AUDIO",)
    FUNCTION = "load_audio"
    CATEGORY = "Custom/EasyAudio"

    def load_audio(self, audio_file):
        if audio_file == "none_yet":
            raise ValueError("🚨 请先点击节点上的 'upload' 按钮上传音频文件！")
            
        # 自动拼接完整路径
        audio_path = folder_paths.get_annotated_filepath(audio_file)
        
        # 加载音频并包装成 FishSpeech 认识的标准格式
        waveform, sample_rate = torchaudio.load(audio_path)
        audio = {"waveform": waveform.unsqueeze(0), "sample_rate": sample_rate}
        
        return (audio, )

NODE_CLASS_MAPPINGS = {
    "EasyLoadAudio": EasyLoadAudio
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "EasyLoadAudio": "🌟 终极一键音频加载"
}
