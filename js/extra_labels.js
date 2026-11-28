// Anima 相机额外提示词 - 中文化修正
// 修正 ComfyUI 对前两个参数 label 不生效的问题
import { app } from "../../scripts/app.js";

const NODE_TYPE = "CameraExtraConfigNode";

const LEGACY_ANGLES = { "\u65e0": "없음", "\u6781\u9650\u4fef\u89c6": "극단적 하이 앵글", "\u6781\u9650\u4ef0\u89c6": "극단적 로우 앵글" };

app.registerExtension({
    name: "AnimaCamera.ExtraLabels",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name !== NODE_TYPE) return;
        const originalOnConfigure = nodeType.prototype.onConfigure;
        nodeType.prototype.onConfigure = function () {
            const result = originalOnConfigure?.apply(this, arguments);
            const angle = this.widgets?.find(widget => widget.name === "extreme_type");
            if (angle && Object.hasOwn(LEGACY_ANGLES, angle.value)) {
                angle.value = LEGACY_ANGLES[angle.value];
            }
            return result;
        };
        const origOnNodeCreated = nodeType.prototype.onNodeCreated;
        nodeType.prototype.onNodeCreated = function () {
            const r = origOnNodeCreated?.apply(this, arguments);
            // 修正标签显示
            const labels = { extreme_type: "극단적 앵글", extreme_weight: "극단적 앵글 가중치" };
            for (const w of this.widgets || []) {
                if (labels[w.name]) w.label = labels[w.name];
            }
            return r;
        };
    },
});
