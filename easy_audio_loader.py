import os
import torchaudio
import folder_paths

class EasyLoadAudio:
    @classmethod
    def INPUT_TYPES(s):
        input_dir = folder_paths.get_input_directory()
        if not os.path.exists(input_dir):
            os.makedirs(input_dir)
            
        files = [f for f in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, f))]
        audio_files = [f for f in files if f.lower().endswith(('.wav', '.mp3', '.ogg', '.flac', '.m4a'))]
        
        # 防止列表为空导致前端崩溃
        if not audio_files:
            audio_files = ["请先上传音频.wav"]
            
        return {
            "required": {
                # ⚠️ 核心修复：这里的参数名必须严格叫 "audio"，前端才会触发 upload 按钮！
                "audio": (sorted(audio_files), {"audio_upload": True}),
            },
        }

    RETURN_TYPES = ("AUDIO",)
    RETURN_NAMES = ("AUDIO",)
    FUNCTION = "load_audio"
    CATEGORY = "Custom/EasyAudio"

    def load_audio(self, audio):
        if audio == "请先上传音频.wav":
            raise ValueError("🚨 请先点击节点上的 'upload' 按钮上传音频文件！")
            
        # 自动获取上传到 input 文件夹的音频完整路径
        audio_path = folder_paths.get_annotated_filepath(audio)
        
        # 加载音频并包装
        waveform, sample_rate = torchaudio.load(audio_path)
        audio_dict = {"waveform": waveform.unsqueeze(0), "sample_rate": sample_rate}
        
        return (audio_dict, )

NODE_CLASS_MAPPINGS = {
    "EasyLoadAudio": EasyLoadAudio
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "EasyLoadAudio": "🌟 终极一键音频加载"
}
