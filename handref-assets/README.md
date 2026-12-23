# handref-assets

[HandRef](https://handref.top) 用到的大文件，网页经自部署的 Xget（`https://xget-5sd.pages.dev/gh/moayuisuda/handref-assets/raw/<提交号>/…`）加载，按提交号固定版本。所有文件都用 gzip 压缩存放（GitHub 以普通二进制返回，传输时不会再压缩），网页下载后自行解压。

- `mediapipe/<版本>/`：`@mediapipe/tasks-vision` 的 wasm 运行时（`vision_wasm_internal.js`、`vision_wasm_internal.wasm`），由 handref 的 `npm run publish-assets` 按已安装版本生成并推送。
- `models/hand_landmarker.task.gzip`：MediaPipe Hand Landmarker（float16），原文件取自 https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task 。

以上均来自 Google MediaPipe，按 Apache License 2.0 再分发，见 `LICENSE` 与 `NOTICE`。
