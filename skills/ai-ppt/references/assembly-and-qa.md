# 组装、总览图与逐页校验

目录：[manifest](#manifest) · [总览图](#总览图) · [嵌本地视频](#嵌本地视频) · [QA 循环](#qa-循环) · [故障速查](#故障速查) · [交付](#交付)

## manifest

`scripts/build_deck.py` 只吃一个 JSON。典型十一页牌：

```json
{
  "output": "deck.pptx",
  "cache_dir": "_cache",
  "slides": [
    {"image": "pages/p01.png", "notes": "第1页口播词……"},
    {"image": "pages/p02.png", "notes": "第2页口播词……",
     "video": {"path": "assets/clip.mp4",
               "poster": "assets/clip_poster.jpg",
               "rect": [6.25, 1.9, 6.25, 3.52]}}
  ]
}
```

- `image` 可以是 URL（自动下载缓存）或本地路径；重复运行不会重复下载。
- **相对路径按 manifest 所在文件夹解析**，所以样例包可以整体拷走也能跑。
- `notes` 就是**逐页口播词**，写进演讲者备注。这是整页生图版最大的价值：图上是短句，备注里是完整讲稿。
- **`cache_dir` 不要和源图放同一个文件夹**。脚本会把每页转存成 `page_NN.jpg` 放进 `cache_dir`，和源图混在一起会污染总览图。
- 脚本会打印 warnings：图片比例与页面比例不符（会被拉伸）、视频嵌入失败、输出被占用另存。**有 warning 必须处理，不要直接交付。**

## 总览图

全部页面生完、组装之前，拼一张总览图：

```
python scripts/contact_sheet.py --dir <pages> --pattern "p*.png" --out <sheet.jpg>
python scripts/contact_sheet.py --manifest <manifest.json> --out <sheet.jpg>
```

缩略图尺寸下文字已经糊了，所以这张图**不是校对文字用的**，是看整副牌放在一起顺不顺：

1. 哪几页版式撞脸，连着出现会显得单调；
2. 哪页太空、哪页太挤；
3. 哪页跳出去了，和其他页不是一路；
4. 哪几页连着同一种版式（比如连着三页都是卡片组），听的人会腻。

发现问题就单页定点返工（见 page-image-generation.md 的返工改图），不重做整份。`--pattern` 用来过滤掉 `build_deck.py` 派生进同一文件夹的 `page_NN.jpg`。

## 嵌本地视频

默认不做。用户明确要嵌视频时才走这段。

1. 先瘦身：`python scripts/prep_video.py --input 源.mp4 --out-dir <assets>`。默认 CRF26 / 30fps / 最高 1080p，同时抽好海报帧。
2. `rect` 用英寸，页面 13.333×7.5。**视频宽高比必须等于素材比例**（16:9 素材 → 6.25×3.52、7.0×3.94 这类），否则画面变形。
3. **底图那块区域必须是纯背景**。正确做法：生图时就不生成照片窗，视频直接落在纸纹上。
   - 反面做法：底图画了圆角照片窗，再垫一块纯色圆角矩形去盖——纯色块和纸纹底不一致，用户一眼看出"背景奇怪"。
   - 若已生成了照片窗：用 `image_edit` 把窗去掉换成同色纸纹，而不是加面板。
4. 视频位置要避开底图上的文字与 caption。

## QA 循环

每次组装后**必须**跑一遍，尤其是嵌了视频的页：

```
pwsh -File scripts/export_qa.ps1 -Path <deck.pptx> -OutDir <qa_dir>
```

然后 Read 导出的 PNG（至少读封面、嵌视频页、改过的页）。看四件事：

1. 视频／海报是否落在预定位置，有没有压住文字；
2. 有没有露出底图残留（圆角、色块边缘）；
3. 整页图有没有被拉伸变形；
4. 文字与定稿是否一致。

**没有 PowerPoint 或 WPS 时跳过这一步**（脚本会抛错），改为直接 Read 页面图自查——页面图本身就是最终画面，导出的 PNG 只是多一层"实际渲染"验证。

改图 → 重跑 build_deck → 重跑 export_qa → 再 Read，直到干净。

## 故障速查

| 症状 | 原因 | 处理 |
| --- | --- | --- |
| `PermissionError` 保存失败 | 文件正在 Office 里打开 | 脚本自动另存 `*_new.pptx`；告诉用户新文件名，或请其关闭后重跑 |
| 视频位置显示成静态图 | 编码／容器不被接受，`add_movie` 抛错 | 用 prep_video.py 重编码为 H.264 + yuv420p + AAC 的 mp4 |
| 导出 PNG 全白或报 COM 错 | 无 PowerPoint／WPS | 跳过导出，直接 Read 页面图自查 |
| 用户预览还是旧版 | 预览缓存 | 提示关闭重开；文件本身已是新版 |
| deck 体积过大 | 页面 PNG 直接塞入 | 脚本已转 JPG（q90、≤2000px）；仍大就把 manifest 的 `max_width` 降到 1600 |
| 总览图页数翻倍 | `cache_dir` 和源图同目录 | 用 `--pattern` 过滤，或把 `cache_dir` 改到单独文件夹 |

## 交付

- `.pptx` 等非媒体产物 → `present_files`。
- 页面预览图 → `<RichMediaCard>`，不要用 Markdown 图片语法。
- 每轮改完都要**重新交付最新版**，并一句话说清改了哪页。
- 需要配套演讲稿 Word 时，走 `word` 技能的完整流程，内容以定稿口播词为准，`【】` 内写动作／停顿提示且注明不读出声。
