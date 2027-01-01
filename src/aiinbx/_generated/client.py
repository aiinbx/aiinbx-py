# Generated from @workspace/api-contract by `bun run sdk:generate`. Do not edit.
from __future__ import annotations

from typing_extensions import TypedDict

from .._base import AsyncTransport, SyncTransport
from .._resources import (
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
    AsyncThreads,
    AsyncWebhookEndpoints,
    AsyncWorkspaces,
    Attachments,
    ClaimLinks,
    Domains,
    Emails,
    Events,
    Feedback,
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
    Threads,
    WebhookEndpoints,
    Workspaces,
)


class SharedHeaders(TypedDict, total=False):
    """What the client sends as a header on every request, by the argument that sets each."""

    workspace_id: str
    """Workspace id from `GET /workspaces`, for an OAuth token that reaches several. Sent as
    ``AIInbx-Workspace``.
    """


def shared_headers(values: SharedHeaders) -> dict[str, str]:
    """The headers ``values`` stand for."""
    headers: dict[str, str] = {}
    if "workspace_id" in values:
        headers["AIInbx-Workspace"] = values["workspace_id"]
    return headers


class Resources:
    """Every resource of the API, one namespace each."""

    def __init__(self, client: SyncTransport) -> None:
        self.spaces = Spaces(client)
        self.addresses = Addresses(client)
        self.api_keys = ApiKeys(client)
        self.emails = Emails(client)
        self.threads = Threads(client)
        self.domains = Domains(client)
        self.mailboxes = Mailboxes(client)
        self.oauth_apps = OauthApps(client)
        self.webhook_endpoints = WebhookEndpoints(client)
        self.events = Events(client)
        self.suppressions = Suppressions(client)
        self.pacing_rules = PacingRules(client)
        self.pacing = Pacing(client)
        self.workspaces = Workspaces(client)
        self.members = Members(client)
        self.invitations = Invitations(client)
        self.sandboxes = Sandboxes(client)
        self.claim_links = ClaimLinks(client)
        self.sandbox_emails = SandboxEmails(client)
        self.support = Support(client)
        self.feedback = Feedback(client)
        self.attachments = Attachments(client)


class RawResources:
    """Every resource, answering with the raw response."""

    def __init__(self, client: SyncTransport) -> None:
        self.spaces = RawSpaces(client)
        self.addresses = RawAddresses(client)
        self.api_keys = RawApiKeys(client)
        self.emails = RawEmails(client)
        self.threads = RawThreads(client)
        self.domains = RawDomains(client)
        self.mailboxes = RawMailboxes(client)
        self.oauth_apps = RawOauthApps(client)
        self.webhook_endpoints = RawWebhookEndpoints(client)
        self.events = RawEvents(client)
        self.suppressions = RawSuppressions(client)
        self.pacing_rules = RawPacingRules(client)
        self.pacing = RawPacing(client)
        self.workspaces = RawWorkspaces(client)
        self.members = RawMembers(client)
        self.invitations = RawInvitations(client)
        self.sandboxes = RawSandboxes(client)
        self.claim_links = RawClaimLinks(client)
        self.sandbox_emails = RawSandboxEmails(client)
        self.support = RawSupport(client)
        self.feedback = RawFeedback(client)
        self.attachments = RawAttachments(client)


class AsyncResources:
    """Every resource of the API, one namespace each."""

    def __init__(self, client: AsyncTransport) -> None:
        self.spaces = AsyncSpaces(client)
        self.addresses = AsyncAddresses(client)
        self.api_keys = AsyncApiKeys(client)
        self.emails = AsyncEmails(client)
        self.threads = AsyncThreads(client)
        self.domains = AsyncDomains(client)
        self.mailboxes = AsyncMailboxes(client)
        self.oauth_apps = AsyncOauthApps(client)
        self.webhook_endpoints = AsyncWebhookEndpoints(client)
        self.events = AsyncEvents(client)
        self.suppressions = AsyncSuppressions(client)
        self.pacing_rules = AsyncPacingRules(client)
        self.pacing = AsyncPacing(client)
        self.workspaces = AsyncWorkspaces(client)
        self.members = AsyncMembers(client)
        self.invitations = AsyncInvitations(client)
        self.sandboxes = AsyncSandboxes(client)
        self.claim_links = AsyncClaimLinks(client)
        self.sandbox_emails = AsyncSandboxEmails(client)
        self.support = AsyncSupport(client)
        self.feedback = AsyncFeedback(client)
        self.attachments = AsyncAttachments(client)


class AsyncRawResources:
    """Every resource, answering with the raw response."""

    def __init__(self, client: AsyncTransport) -> None:
        self.spaces = AsyncRawSpaces(client)
        self.addresses = AsyncRawAddresses(client)
        self.api_keys = AsyncRawApiKeys(client)
        self.emails = AsyncRawEmails(client)
        self.threads = AsyncRawThreads(client)
        self.domains = AsyncRawDomains(client)
        self.mailboxes = AsyncRawMailboxes(client)
        self.oauth_apps = AsyncRawOauthApps(client)
        self.webhook_endpoints = AsyncRawWebhookEndpoints(client)
        self.events = AsyncRawEvents(client)
        self.suppressions = AsyncRawSuppressions(client)
        self.pacing_rules = AsyncRawPacingRules(client)
        self.pacing = AsyncRawPacing(client)
        self.workspaces = AsyncRawWorkspaces(client)
        self.members = AsyncRawMembers(client)
        self.invitations = AsyncRawInvitations(client)
        self.sandboxes = AsyncRawSandboxes(client)
        self.claim_links = AsyncRawClaimLinks(client)
        self.sandbox_emails = AsyncRawSandboxEmails(client)
        self.support = AsyncRawSupport(client)
        self.feedback = AsyncRawFeedback(client)
        self.attachments = AsyncRawAttachments(client)
