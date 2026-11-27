import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { Quaternion, SceneGraphSummary, SceneNode, TRSMatrixResult, Transform3D, Vec3 } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createScene3dClient(baseUrl = '/api/scene-3d') {
  return {
    async eulerToQuat(eulerDeg: Vec3): Promise<Quaternion> {
      const res = await fetch(`${baseUrl}/math/euler-to-quat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(eulerDeg),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async composeTrs(transform: Transform3D): Promise<TRSMatrixResult> {
      const res = await fetch(`${baseUrl}/math/trs-matrix`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(transform),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async computeBounds(nodes: SceneNode[]): Promise<SceneGraphSummary> {
      const res = await fetch(`${baseUrl}/scene/bounds`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(nodes),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
