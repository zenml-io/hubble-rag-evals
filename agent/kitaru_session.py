"""Tag and annotate Kitaru sessions after local recording."""

from __future__ import annotations

import asyncio
import uuid

from kitaru.api_models.v1.filter import FilterCondition, FilterOp
from kitaru.api_models.v1.session import SessionListParams
from kitaru.api_models.v1.tag import TagCreateRequest, TagLinkCreateRequest, TagResourceType
from kitaru.client.api_client import KitaruAPIClient
from kitaru.client.exceptions import APIError


async def _get_or_create_tag(client: KitaruAPIClient, name: str) -> uuid.UUID:
    try:
        created = await client.tags.create(TagCreateRequest(name=name))
        return created.id
    except APIError as error:
        if error.status_code != 409:
            raise
    async for tag in client.tags.iter():
        if tag.name == name:
            return tag.id
    raise RuntimeError(f"Tag {name!r} reported duplicate but was not found")


async def _annotate_session(
    session_id: uuid.UUID,
    *,
    case_id: str,
    category: str,
    extra_tags: tuple[str, ...],
) -> None:
    client = KitaruAPIClient()
    try:
        # Completed recorded sessions reject metadata patches; tags are the
        # supported way to attach case_id and category for cohort selection.
        tag_names = (f"case-{case_id}", f"category-{category}", *extra_tags)
        for name in tag_names:
            tag_id = await _get_or_create_tag(client, name)
            await client.tags.create_link(
                tag_id,
                TagLinkCreateRequest(
                    resource_type=TagResourceType.SESSION,
                    resource_id=session_id,
                ),
            )
    finally:
        await client.close()


async def _find_session_id_by_name(name: str) -> uuid.UUID | None:
    client = KitaruAPIClient()
    try:
        page = await client.sessions.list(
            SessionListParams(
                size=20,
                filter=FilterCondition(field="name", op=FilterOp.EQ, value=name),
            )
        )
        if not page.items:
            return None
        latest = max(page.items, key=lambda item: item.created)
        return latest.id
    finally:
        await client.close()


def find_session_id(session_name: str) -> uuid.UUID | None:
    """Return the newest session id whose name equals ``session_name``."""

    return asyncio.run(_find_session_id_by_name(session_name))


def annotate_recorded_session(
    session_name: str,
    *,
    case_id: str,
    category: str,
    extra_tags: tuple[str, ...] = (),
) -> uuid.UUID | None:
    """Apply tags; return the session id when found."""

    session_id = asyncio.run(_find_session_id_by_name(session_name))
    if session_id is None:
        return None
    try:
        asyncio.run(
            _annotate_session(
                session_id,
                case_id=case_id,
                category=category,
                extra_tags=extra_tags,
            )
        )
    except APIError:
        raise
    return session_id