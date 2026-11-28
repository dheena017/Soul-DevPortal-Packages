# @workspace/watermark-qr — Watermarking & QR Code Studio

> **Domain**: 7. Brand, Marketing & E-Commerce · **Layer**: Layer 2 · **Python**: `workspace-watermark-qr`

QR/SVG generation, invisible watermarks, and FFmpeg overlays.

## What Is @workspace/watermark-qr Used For?
`@workspace/watermark-qr` handles brand protection, media attribution overlays, and scannable QR code generation:
1. **FFmpeg Watermark Overlays**: Computes pixel-accurate placement (`top-left`, `bottom-right`, `center`, `tile`), scaling, opacity, and FFmpeg `overlay` filter strings.
2. **Structured QR Code Specs**: Formats `url`, `wifi`, `vcard`, and plain-text payloads with configurable error correction (`L`/`M`/`Q`/`H`) and module sizing.
3. **Proofing & Asset Protection**: Lets creative studios stamp client review exports and embed campaign tracking QR codes in video or print assets.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `qrcode.react`, `react-konva`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `segno`, `invisible-watermark`

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `compute_qr_spec`, `compute_watermark_placement`, `format_qr_payload`, `router`
- **Models / Types**: `QRErrorCorrection`, `QRPayloadType`, `QRSpecRequest`, `QRSpecResult`, `WatermarkPlacement`, `WatermarkPosition`, `WatermarkRequest`

```python
from watermark_qr.external import router, compute_watermark_placement, compute_qr_spec, format_qr_payload
```

## FastAPI Routes (`/api/watermark-qr`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/watermark-qr/watermark-filter` | Compute watermark placement coordinates and FFmpeg overlay filter. |
| `POST` | `/api/watermark-qr/qr-spec` | Format QR payload and calculate matrix/pixel specifications. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `buildWatermarkFilter`, `buildQRSpec`
- **Types**: `PackageMeta`, `QRErrorCorrection`, `QRPayloadType`, `QRSpecRequest`, `QRSpecResult`, `WatermarkPlacement`, `WatermarkPosition`, `WatermarkRequest`

```ts
import { getPackageMeta, buildWatermarkFilter, buildQRSpec } from '@workspace/watermark-qr';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_watermark_qr.py` |
| **Demo Run** | `python Preview/run_watermark_qr.py --demo` |
| **JSON Demo** | `python Preview/run_watermark_qr.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
