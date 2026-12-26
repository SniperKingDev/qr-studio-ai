import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Transmet les appels /api/... à FastAPI
  async rewrites() {
    return [
      { source: "/api/:path*", destination: "http://127.0.0.1:8000/:path*" },
    ];
  },

  /* config options here */
  cacheComponents: true,
  partialPrefetching: true,
};

export default nextConfig;
