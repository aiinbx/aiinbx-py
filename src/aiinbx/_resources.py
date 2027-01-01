"""The resources as the client exposes them: everything the contract
generates, plus what only an SDK can offer — walking a thread's messages.
The contract's ``extended`` list says which classes are subclassed here.
"""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator

from ._base import Timeout
from ._generated.resources import (
    Addresses,
    ApiKeys,
    AsyncAddresses,
    AsyncApiKeys,
    AsyncAttachments,
    AsyncClaimLinks,
    AsyncDomains,
    AsyncEmails,
    AsyncEvents,
    AsyncFeedback,
    AsyncInvitations,
    AsyncMailboxes,
    AsyncMembers,
    AsyncOauthApps,
    AsyncPacing,
    AsyncPacingRules,
    AsyncRawAddresses,
    AsyncRawApiKeys,
    AsyncRawAttachments,
    AsyncRawClaimLinks,
    AsyncRawDomains,
    AsyncRawEmails,
    AsyncRawEvents,
    AsyncRawFeedback,
    AsyncRawInvitations,
    AsyncRawMailboxes,
    AsyncRawMembers,
    AsyncRawOauthApps,
    AsyncRawPacing,
    AsyncRawPacingRules,
    AsyncRawSandboxEmails,
    AsyncRawSandboxes,
    AsyncRawSpaces,
    AsyncRawSupport,
    AsyncRawSuppressions,
    AsyncRawThreads,
    AsyncRawWebhookEndpoints,
    AsyncRawWorkspaces,
    AsyncSandboxEmails,
    AsyncSandboxes,
    AsyncSpaces,
    AsyncSupport,
    AsyncSuppressions,
    AsyncWebhookEndpoints,
    AsyncWorkspaces,
    Attachments,
    ClaimLinks,
    Domains,
    Emails,
    Events,
    Feedback,
    GeneratedAsyncThreads,
    GeneratedThreads,
    Invitations,
    Mailboxes,
    Members,
    OauthApps,
    Pacing,
    PacingRules,
    RawAddresses,
    RawApiKeys,
    RawAttachments,
    RawClaimLinks,
    RawDomains,
    RawEmails,
    RawEvents,
    RawFeedback,
    RawInvitations,
    RawMailboxes,
    RawMembers,
    RawOauthApps,
    RawPacing,
    RawPacingRules,
    RawSandboxEmails,
    RawSandboxes,
    RawSpaces,
    RawSupport,
    RawSuppressions,
    RawThreads,
    RawWebhookEndpoints,
    RawWorkspaces,
    SandboxEmails,
    Sandboxes,
    Spaces,
    Support,
    Suppressions,
    WebhookEndpoints,
    Workspaces,
)
from .models import FullEmail, FullThread

__all__ = [
    "Addresses",
    "ApiKeys",
    "AsyncAddresses",
    "AsyncApiKeys",
    "AsyncAttachments",
    "AsyncClaimLinks",
    "AsyncDomains",
    "AsyncEmails",
    "AsyncEvents",
    "AsyncFeedback",
    "AsyncInvitations",
    "AsyncMailboxes",
    "AsyncMembers",
    "AsyncOauthApps",
    "AsyncPacing",
    "AsyncPacingRules",
    "AsyncRawAddresses",
    "AsyncRawApiKeys",
    "AsyncRawAttachments",
    "AsyncRawClaimLinks",
    "AsyncRawDomains",
    "AsyncRawEmails",
    "AsyncRawEvents",
    "AsyncRawFeedback",
    "AsyncRawInvitations",
    "AsyncRawMailboxes",
    "AsyncRawMembers",
    "AsyncRawOauthApps",
    "AsyncRawPacing",
    "AsyncRawPacingRules",
    "AsyncRawSandboxEmails",
    "AsyncRawSandboxes",
    "AsyncRawSpaces",
    "AsyncRawSupport",
    "AsyncRawSuppressions",
    "AsyncRawThreads",
    "AsyncRawWebhookEndpoints",
    "AsyncRawWorkspaces",
    "AsyncSandboxEmails",
    "AsyncSandboxes",
    "AsyncSpaces",
    "AsyncSupport",
    "AsyncSuppressions",
    "AsyncThreads",
    "AsyncWebhookEndpoints",
    "AsyncWorkspaces",
    "Attachments",
    "ClaimLinks",
    "Domains",
    "Emails",
    "Events",
    "Feedback",
    "Invitations",
    "Mailboxes",
    "Members",
    "OauthApps",
    "Pacing",
    "PacingRules",
    "RawAddresses",
    "RawApiKeys",
    "RawAttachments",
    "RawClaimLinks",
    "RawDomains",
    "RawEmails",
    "RawEvents",
    "RawFeedback",
    "RawInvitations",
    "RawMailboxes",
    "RawMembers",
    "RawOauthApps",
    "RawPacing",
    "RawPacingRules",
    "RawSandboxEmails",
    "RawSandboxes",
    "RawSpaces",
    "RawSupport",
    "RawSuppressions",
    "RawThreads",
    "RawWebhookEndpoints",
    "RawWorkspaces",
    "SandboxEmails",
    "Sandboxes",
    "Spaces",
    "Support",
    "Suppressions",
    "Threads",
    "WebhookEndpoints",
    "Workspaces",
]


def _next_message_cursor(thread: FullThread, seen: set[str]) -> str | None:
    cursor = thread["messages_next_cursor"]
    if not cursor:
        return None
    if cursor in seen:
        raise RuntimeError("API returned the same message cursor more than once")
    seen.add(cursor)
    return cursor


class Threads(GeneratedThreads):
    def iter_messages(
        self,
        thread_id: str,
        *,
        message_limit: int | None = None,
        timeout: Timeout = None,
    ) -> Iterator[FullEmail]:
        """Every message in a thread, oldest first, across every page."""
        cursor: str | None = None
        seen: set[str] = set()
        while True:
            thread = self.retrieve(
                thread_id,
                message_limit=message_limit,
                message_cursor=cursor,
                timeout=timeout,
            )
            yield from thread["messages"]
            cursor = _next_message_cursor(thread, seen)
            if cursor is None:
                return


class AsyncThreads(GeneratedAsyncThreads):
    async def iter_messages(
        self,
        thread_id: str,
        *,
        message_limit: int | None = None,
        timeout: Timeout = None,
    ) -> AsyncIterator[FullEmail]:
        """Every message in a thread, oldest first, across every page."""
        cursor: str | None = None
        seen: set[str] = set()
        while True:
            thread = await self.retrieve(
                thread_id,
                message_limit=message_limit,
                message_cursor=cursor,
                timeout=timeout,
            )
            for message in thread["messages"]:
                yield message
            cursor = _next_message_cursor(thread, seen)
            if cursor is None:
                return
