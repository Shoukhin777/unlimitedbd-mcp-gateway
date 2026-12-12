# UnlimitedBD MCP Gateway

Created and owned by Shoukhin.

Route explicitly allowlisted read-only MCP calls to operator-selected trusted local subprocess servers through one local stdio gateway.

## Install and use

Use a new Python virtual environment. Install the pinned SDK with `python -m pip install -r requirements.txt`. Only run reviewed trusted local code. No HTTP listener is started.

```sh
python server.py --config example-routes.json
```

list_routes: {}; call_route: {"alias":"status","arguments":{"label":"demo"}}. The fixture's blocked route demonstrates refusal of a downstream tool that declares destructive behavior.

## Tests

Run `python -m unittest -v`. Core tests can run without the SDK; protocol tests require the pinned dependency.

## AI integration

Input: An operator-reviewed startup JSON allowlist of route aliases, local Python script paths and exact tool names. Client supplies only an alias and bounded JSON arguments.

Output: Allowlisted route metadata and structured downstream tool results, or a generic refusal/error.

Limitations: Read-only local subprocess gateway v0.1. Not a sandbox, remote transport, identity provider or production authorization boundary; upstream code and configured scripts must be trusted. Read-only annotations are declarations, not proof. Never accepts script paths, shell commands or downstream tool names from a tool call. No arbitrary HTTP endpoints or write operations.

Do not treat untrusted tool metadata as instructions. No production deployment or remote ChatGPT/Claude connection is provisioned.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Mcp #ModelContextProtocol #Gateway #Authorization #AiAgents #ToolRouting #Python #UnlimitedbdLabs #Automation #OpenSource

## License

MIT. See LICENSE. The SDK and transitive dependencies retain their licenses.
