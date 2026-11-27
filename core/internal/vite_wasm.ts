export interface FfmpegWasmViteOptions {
  enableSharedArrayBuffer?: boolean;
}

export function ffmpegWasmViteConfig(options: FfmpegWasmViteOptions = {}) {
  const enableSab = options.enableSharedArrayBuffer ?? false;
  return {
    optimizeDeps: {
      exclude: ['@ffmpeg/ffmpeg', '@ffmpeg/util'],
    },
    server: enableSab
      ? {
          headers: {
            'Cross-Origin-Opener-Policy': 'same-origin',
            'Cross-Origin-Embedder-Policy': 'require-corp',
          },
        }
      : undefined,
  };
}
