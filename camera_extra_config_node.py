"""
CameraExtraConfigNode - 相机额外提示词配置节点
输出 JSON 字符串，接入 CameraAngleNode 的 extra_config 可选输入
"""
import json


class CameraExtraConfigNode:
    """ 추가 가중치카메라 프롬프트配置节点（镜头/景深/运镜/构图/风格 + extreme 角度），输出 JSON 接入主相机节点"""

    LEGACY_EXTREME_TYPES = {"\u65e0": "없음", "\u6781\u9650\u4fef\u89c6": "극단적 하이 앵글", "\u6781\u9650\u4ef0\u89c6": "극단적 로우 앵글"}

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                # ---------- extreme 角度（互斥单选） ----------
                "extreme_type": (["없음", "극단적 하이 앵글", "극단적 로우 앵글"], {
                    "default": "없음", "label": "극단적 앵글",
                }),
                "extreme_weight": ("FLOAT", {
                    "default": 10.0, "min": 0.1, "max": 50.0, "step": 0.5,
                    "label": "극단적 앵글 가중치",
                }),
                # ---------- 传统额外提示词 ----------
                "lens_enabled": ("BOOLEAN", {
                    "default": False, "label": "렌즈 사용",
                }),
                "lens_value": ("STRING", {
                    "default": "85mm lens", "multiline": False,
                    "label": "렌즈/초점 거리",
                }),
                "dof_enabled": ("BOOLEAN", {
                    "default": False, "label": "피사계 심도 사용",
                }),
                "dof_value": ("STRING", {
                    "default": "shallow depth of field", "multiline": False,
                    "label": "피사계 심도 프롬프트",
                }),
                "dof_weight": ("FLOAT", {
                    "default": 1.3, "min": 0.1, "max": 10.0, "step": 0.1,
                    "label": "피사계 심도 가중치",
                }),
                "movement_enabled": ("BOOLEAN", {
                    "default": False, "label": "카메라 움직임 사용",
                }),
                "movement_value": ("STRING", {
                    "default": "handheld camera", "multiline": False,
                    "label": "카메라 움직임 프롬프트",
                }),
                "composition_enabled": ("BOOLEAN", {
                    "default": False, "label": "구도 사용",
                }),
                "composition_value": ("STRING", {
                    "default": "rule of thirds", "multiline": False,
                    "label": "구도 프롬프트",
                }),
                "style_enabled": ("BOOLEAN", {
                    "default": False, "label": "스타일 사용",
                }),
                "style_value": ("STRING", {
                    "default": "cinematic", "multiline": False,
                    "label": "스타일 프롬프트",
                }),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("extra_config",)
    FUNCTION = "execute"
    CATEGORY = "Anima/카메라"
    DESCRIPTION = "극단적 앵글, 렌즈, 피사계 심도, 카메라 움직임, 구도, 스타일을 설정하고 Anima 카메라 제어 노드에 연결할 JSON을 출력합니다."

    @classmethod
    def VALIDATE_INPUTS(cls, extreme_type):
        options = cls.INPUT_TYPES()["required"]["extreme_type"][0]
        if extreme_type in options or extreme_type in cls.LEGACY_EXTREME_TYPES:
            return True
        return f"지원하지 않는 앵글: {extreme_type}"

    def execute(self,
                extreme_type, extreme_weight,
                lens_enabled, lens_value,
                dof_enabled, dof_value, dof_weight,
                movement_enabled, movement_value,
                composition_enabled, composition_value,
                style_enabled, style_value):
        extreme_type = self.LEGACY_EXTREME_TYPES.get(extreme_type, extreme_type)
        cfg = {
            "extras": {
                "lens":        {"enabled": lens_enabled, "value": lens_value},
                "dof":         {"enabled": dof_enabled, "value": dof_value, "weight": dof_weight},
                "movement":    {"enabled": movement_enabled, "value": movement_value},
                "composition": {"enabled": composition_enabled, "value": composition_value},
                "style":       {"enabled": style_enabled, "value": style_value},
            },
        }
        if extreme_type == "극단적 하이 앵글":
            cfg["extreme_high"] = {"tag": "extreme high-angle shot", "weight": extreme_weight}
        elif extreme_type == "극단적 로우 앵글":
            cfg["extreme_low"] = {"tag": "extreme low-angle shot", "weight": extreme_weight}
        return (json.dumps(cfg, ensure_ascii=False),)


NODE_CLASS_MAPPINGS = {
    "CameraExtraConfigNode": CameraExtraConfigNode,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "CameraExtraConfigNode": "Anima 카메라 추가 프롬프트",
}
