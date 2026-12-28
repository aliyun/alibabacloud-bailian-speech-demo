import asyncio
import json
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest


@pytest.fixture
def client(monkeypatch):
    samples = Path(__file__).resolve().parents[1]
    monkeypatch.syspath_prepend(str(samples / "conversation/fun-audiochat-realtime"))
    from fun_realtime import RealtimeClient

    client = RealtimeClient(api_key="unused")
    client._ws = AsyncMock()
    return client


def test_function_output_and_response_have_distinct_ids(client):
    with patch("time.time", return_value=1234):
        asyncio.run(client.send_function_output("call-1", "done"))

    output, response = [json.loads(call.args[0]) for call in client._ws.send.await_args_list]
    assert output["item"]["call_id"] == "call-1"
    assert response["type"] == "response.create"
    assert output["event_id"] != response["event_id"]


def test_send_event_keeps_the_input_reusable_and_respects_explicit_ids(client):
    event = {"type": "response.create"}

    async def send():
        await client.send_event(event)
        await client.send_event(event)
        await client.send_event({**event, "event_id": "explicit"})

    asyncio.run(send())

    assert event == {"type": "response.create"}
    ids = [json.loads(call.args[0])["event_id"] for call in client._ws.send.await_args_list]
    assert ids[0] != ids[1]
    assert ids[2] == "explicit"
