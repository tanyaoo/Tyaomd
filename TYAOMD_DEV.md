# Tyaomd 开发副本

本目录从 [ColaMD](https://github.com/marswaveai/ColaMD) 克隆，起点为提交 `d2704af`（ColaMD 2.8.3）。官方仓库配置为 `upstream`，本地开发分支为 `tyaomd/main`，自有仓库为 [tanyaoo/Tyaomd](https://github.com/tanyaoo/Tyaomd)（公开）。产品名、Windows 安装包标识和透明圆角折页图标已改为 Tyaomd，未配置上游更新源。部分界面文字和 macOS/Linux 图标仍沿用 ColaMD，跨平台正式分发前需要继续检查。

## 本地开发

```powershell
npm ci
npm run dev
```

构建：`npm run build`。静态检查：`npm run check:ci`。Windows 上的验收缓存已改用临时目录；`verify:docx` 仍依赖系统 `unzip`，当前环境无法完成。Windows NSIS 安装包已构建，并完成本机安装与启动验证；桌面图标缓存已刷新。Fomo 内嵌写作入口仍在方案研究阶段，尚未实现。

## 发布

当前发布版本为 `2.9.2`。推送 `v2.9.2` 标签后由 `.github/workflows/release.yml` 构建并发布安装包。发布前需确认版本号、`resources/demo/changelog.md` 和 `package-lock.json` 一致。

## 来源与许可

ColaMD 使用 MIT 许可证。保留仓库原有的 `LICENSE` 及版权声明；发布衍生版本时也需随副本保留。第三方依赖和素材在发布前另行检查。
