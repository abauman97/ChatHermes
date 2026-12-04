# Hermes native wire sources

Wire types, events and `JsonRpcRequestChannel` come from
NousResearch/hermes-agent, `apps/shared/src`, MIT (see LICENSE).
The reviewed native runtime is release v0.23.6 at
`a6d60eda2aa6d0bf59189a79647ca8e35600a141`.

`gateway-contract.generated.ts` and `gateway-events.ts` are copied from that
release and formatted with Vite+. These shared type declarations include Desktop
canonical events; copying them does not enable those client behaviors. The
request-channel adapter retains ChatHermes's native-only surface and excludes
local onboarding.

ChatHermes connects directly to authenticated same-origin `/api/ws` with explicit
profile routing. It accepts one native contract and rejects incompatible
snapshots. No protocol translation or application stores belong here.
Update the shared files together with runtime contract and live tests.
