import asyncio
import httpx
from core.schemas import PostResponse


async def test_fetch_multiple_posts_concurrently(api_client: httpx.AsyncClient):
    post_ids = range(1, 6)
    tasks = [api_client.get(f"/posts/{post_id}") for post_id in post_ids]
    responses = await asyncio.gather(*tasks)

    for i, response in enumerate(responses, start=1):
        assert response.status_code == 200
        post = PostResponse.model_validate(response.json())
        assert post.id == i
        assert post.userId > 0
        assert len(post.title) >= 1
        assert len(post.body) >= 1
