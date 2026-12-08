# プロモーション動画の仕組み：PC のセットアップ

Blender は PC で動かし、PC の Claude Code から MCP（Blender MCP）経由で操作する。
クラウドのセッションからは PC の Blender を操作できないので、モデリングとレンダリングは PC の Claude Code で行う。

## 1. 必要なもの

- Blender 3.0 以降
- uv（Python のツール。`uvx` コマンドを使う）
  - Mac：`brew install uv`
  - Windows：`powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`
- ffmpeg（動画の結合・編集用）
  - Mac：`brew install ffmpeg`
  - Windows：`winget install ffmpeg`

## 2. Blender MCP を入れる

コミュニティ版の blender-mcp（https://github.com/ahujasid/blender-mcp）を使う手順。
Blender 公式の MCP サーバー（Blender 5.1 以降、Blender Lab）もあるので、使う場合はその手順に従う。

1. リポジトリの `addon.py` をダウンロードする。
2. Blender の「編集 → プリファレンス → アドオン → インストール」で `addon.py` を選び、有効にする。
3. Blender の 3D ビューポートで N キーを押し、サイドバーの「BlenderMCP」タブで「Connect to Claude」を押す。
4. PC のターミナルで、このリポジトリのフォルダに移動して次を実行する。

   ```
   claude mcp add blender uvx blender-mcp
   ```

5. Claude Code を起動し、`/mcp` で blender がつながっていることを確認する。

## 3. 注意

- Blender MCP は、Claude が書いた Python コードを Blender 内でそのまま実行する。作業前に .blend ファイルを保存し、大事なファイルを開いたまま使わない。
- Blender に接続できる MCP サーバーは同時に1つだけ（同じポートを使うため）。
- 手順はツールの更新で変わることがある。うまくいかない場合は上のリポジトリの README を確認する。

## 4. Seedance（未設定）

動画生成のサービス（BytePlus ModelArk、または fal.ai などの代理サービス）は未決定。
決まったら、API キーの置き場所と生成スクリプトを `.claude/skills/promo-video/SKILL.md` の「Seedance で生成」に追記する。
API キーはリポジトリにコミットしない（環境変数で渡す）。
