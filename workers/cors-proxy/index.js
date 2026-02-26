export default {
  async fetch(request, env, ctx) {
    // 仅允许 GET
    if (request.method !== 'GET') {
      return new Response("Method Not Allowed", { status: 405 });
    }

    const url = new URL(request.url);
    let targetUrl = url.searchParams.get('url');

    if (!targetUrl) {
      return new Response("用法: ?url=URL", {
        status: 400,
        headers: { "Content-Type": "text/plain;charset=UTF-8" }
      });
    }

    // 协议补全
    if (!targetUrl.startsWith('http')) {
      targetUrl = 'https://' + targetUrl;
    }

    try {
      const response = await fetch(targetUrl, {
        method: 'GET',
        headers: {
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
          "Accept": "*/*",
          "Accept-Encoding": "gzip, deflate, br"
        },
        redirect: 'follow'
      });

      // 流式传输（支持任意大小文件）
      const { readable, writable } = new TransformStream();
      response.body.pipeTo(writable).catch(() => {});

      // 精简响应头
      const headers = new Headers({
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Expose-Headers": "Content-Length, Content-Disposition"
      });

      // 只透传必要头
      ['content-type', 'content-length', 'content-disposition', 'etag']
        .forEach(h => {
          const v = response.headers.get(h);
          if (v) headers.set(h, v);
        });

      return new Response(readable, {
        status: response.status,
        headers: headers
      });

    } catch (err) {
      return new Response("Error: " + err.message, { status: 502 });
    }
  }
};
