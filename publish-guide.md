# Publish and run guide

The Python and npm distributions intentionally use the same public name and
version: `ai-platform-learning==0.1.0`. A published version cannot be replaced,
so run every verification command below before uploading it.

## PyPI (`ai-platform-learning`)

Build and publish:
```bash
uv build --no-sources
uvx twine check dist/*.whl dist/*.tar.gz
uv publish --token "$UV_PUBLISH_TOKEN" dist/*.whl dist/*.tar.gz
```

Keep npm archives out of `dist/`. Do not run `uv publish dist/*`, because npm's
`.tgz` is not a valid Python source distribution. If one Python artifact was
already uploaded before a failure, publish only the missing file, for example:

```powershell
uv publish dist\ai_platform_learning-0.1.0-py3-none-any.whl
```

Install and run:
```bash
pip install ai-platform-learning
learn start
```

## uvx (`uvx ai-platform-learning`)

Run once after publish:
```bash
uvx ai-platform-learning
# equivalent explicit package/command selection:
uvx --from ai-platform-learning learn start
```

## npx (`npx ai-platform-learning`)

The npm package bundles the Python source and learning content. The launcher
locates Python 3.11+ locally; users do not need to install the PyPI package too.

Publish npm package (from repo root):
```bash
npm pack --dry-run
npm pack --pack-destination npm-dist
npm publish
```

Run:
```bash
npx ai-platform-learning start
```

Do not paste registry tokens into issue comments or chat. Authenticate locally
with `npm login`, or provide `NODE_AUTH_TOKEN` through the publishing environment.
