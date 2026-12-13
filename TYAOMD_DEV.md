# Tyaomd 开发副本

本目录从 [ColaMD](https://github.com/marswaveai/ColaMD) 克隆，起点为提交 `d2704af`（ColaMD 2.8.3）。官方仓库配置为 `upstream`，本地开发分支为 `tyaomd/main`。尚未配置自己的远端仓库。Windows 安装包标识和产品名已改为 Tyaomd，且未配置上游更新源；图标及部分界面文字仍沿用 ColaMD，正式分发前需要完成品牌替换。

## 本地开发

```powershell
npm ci
npm run dev
```

构建：`npm run build`。静态检查：`npm run check:ci`。Windows 上的验收缓存已改用临时目录；`verify:docx` 仍依赖系统 `unzip`，当前环境无法完成。Windows NSIS 安装包已构建，但安装、右键交互和系统文件关联尚未在桌面实测。

## 来源与许可

ColaMD 使用 MIT 许可证。保留仓库原有的 `LICENSE` 及版权声明；发布衍生版本时也需随副本保留。第三方依赖和素材在发布前另行检查。
