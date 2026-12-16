# Tyaomd

一款面向中文写作者的 Markdown 编辑器，基于 [ColaMD](https://github.com/marswaveai/ColaMD) 开发。希望不熟悉 Markdown 语法的人，也能用鼠标完成常见的写作和排版。

**语言 / Language:** [中文](README.md) · [English](README_EN.md)

> Tyaomd 是独立开发的衍生版本。原项目 ColaMD 及其贡献者保留了原有署名，Tyaomd 的问题和改进请反馈到 [本仓库](https://github.com/tanyaoo/Tyaomd/issues)。

## 目前可以做什么

- **边写边看效果**：默认在正文上直接渲染标题、列表、引用、代码、数学公式和 Mermaid 图表；需要改原始标记时再切换源码模式。
- **右键完成常用操作**：在正文上右键可以设置标题、加粗、斜体、链接、引用、列表，插入表格，移动当前行和调整章节顺序。链接通过弹窗填写显示文字和网址，不需要先复制网址。
- **表格编辑**：在表格单元格上右键可以插入、删除行列。
- **图片粘贴和拖入**：保存后的文档支持选择、拖入或粘贴图片，图片保存在文档旁的 `images` 文件夹，正文使用相对路径。剪贴板图片可以直接按 `Ctrl+V` 插入。
- **日常写作辅助**：查找替换、文档大纲、标签页、最近文件、字号和字体设置、自动保存及外部文件改动同步。
- **导出与复制**：支持 PDF、HTML、Word、图片导出，也可以带格式复制到其他编辑器。
- **Windows 桌面集成**：安装后可从开始菜单或桌面启动，注册 Markdown 文件关联；图标采用折页与纸页的浅色视觉方案。

功能细节以本仓库实际代码为准；部分编辑交互仍在验证中。

## 从源码运行

需要 Node.js 20 或更新版本，以及 npm。

```powershell
npm ci
npm run dev
```

构建渲染、主进程与预加载代码：

```powershell
npm run build
```

运行类型检查和项目验证：

```powershell
npm run check:ci
```

Windows 上部分校验依赖 `unzip` 等系统工具，未安装时对应检查可能无法完成。

## 构建 Windows 安装包

```powershell
npm run dist:win
```

构建产物位于 `release/`。首次打包需要本机已有 Electron 或能访问下载源；当前未配置代码签名证书，Windows 可能提示未知发布者。应用版本沿用 `package.json` 中的版本号。

## 与 Fomo 的关系

正在研究将 Tyaomd 的编辑能力内嵌到 Fomo 长文写作中，使 Fomo 用户可以在一个应用里完成写作。目前 Fomo 内嵌入口尚未完成，Tyaomd 仍作为独立桌面编辑器使用。

## 项目结构

- `src/main/`：Electron 主进程、窗口、文件与系统集成。
- `src/preload/`：主进程与渲染进程之间的安全接口。
- `src/renderer/`：编辑器外壳、CodeMirror 核心、主题与写作交互。
- `resources/`：应用图标、安装脚本和模板。
- `brand/`：Tyaomd 品牌探索、图标资源和生成脚本。
- `docs/`：写作体验规划、开发与打包说明。

## 来源与许可

项目基于 [marswaveai/ColaMD](https://github.com/marswaveai/ColaMD) 的 MIT 许可代码。原版权声明和第三方依赖声明随项目保留，详见 [LICENSE](LICENSE) 与依赖各自的许可文件。Tyaomd 的修改与新增品牌资源同样按 MIT 许可提供。
