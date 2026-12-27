import asyncio
from pathlib import Path
from unittest.mock import AsyncMock, Mock

import pytest
from websockets.exceptions import ConnectionClosedError, ConnectionClosedOK
from websockets.frames import Close


@pytest.mark.parametrize("code", [1000, 1011])
def test_event_iterator_distinguishes_clean_and_failed_close(monkeypatch, code):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from fun_realtime import RealtimeClient

    async def incoming():
        yield '{"type":"session.created","session":{"id":"fixture"}}'
        error = ConnectionClosedOK if code == 1000 else ConnectionClosedError
        raise error(Close(code, "finished"), None)

    async def run():
        client = RealtimeClient(api_key="unused")
        socket = Mock()
        socket.__aiter__ = lambda self: incoming()
        socket.close = AsyncMock()
        client._ws = socket
        events = client.__aiter__()
        first = await events.__anext__()
        assert first.raw["session"]["id"] == "fixture"
        expected = StopAsyncIteration if code == 1000 else ConnectionClosedError
        with pytest.raises(expected):
            await events.__anext__()
        await client.close()
        socket.close.assert_awaited_once()

    asyncio.run(run())
