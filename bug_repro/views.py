import httpx
from django.http import StreamingHttpResponse


async def stream_view(_):
    client = httpx.AsyncClient()
    request = client.build_request(
        method="GET", url="https://postman-echo.com/server-events/3"
    )
    response = await client.send(request, stream=True)

    # Need to raise before streaming because streaming_content_generator() swallows exceptions.
    response.raise_for_status()

    async def streaming_content_generator():
        try:
            async for chunk in response.aiter_bytes():
                yield chunk
        finally:
            await response.aclose()
            await client.aclose()

    return StreamingHttpResponse(
        streaming_content=streaming_content_generator(),
        content_type="text/event-stream",
    )
