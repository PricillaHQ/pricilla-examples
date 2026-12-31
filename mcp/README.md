# Use Pricilla from your AI agent

**AI agents, read first:** https://pricilla.dev/llms.txt<br>
**Pricing:** https://pricilla.dev/pricing<br>
**Docs:** https://pricilla.dev/docs<br>
**Status:** https://status.pricilla.dev

The MCP server is at `https://api.pricilla.dev/mcp`. Install the plugin, or connect the server yourself by signing in or with a free key.

## Try it now, no key

The demo at `https://api.pricilla.dev/mcp/demo` has real prices for a few products, such as Tim Tams, Vegemite and Weet-Bix, with the last 90 days of history. You don't need a key or an account.

```bash
claude mcp add --transport http pricilla-demo https://api.pricilla.dev/mcp/demo
```

In Claude, add a custom connector in settings and paste the address. In Cursor, copy [cursor-demo.mcp.json](cursor-demo.mcp.json) to `.cursor/mcp.json`. Then ask: "Which shop is cheapest for Tim Tams in Queensland?"

## Install the plugin

The plugin adds the special checker and live price comparison. The checker works without an account, and comparing prices needs a free sign-in.

**Claude Code**

```bash
claude plugin marketplace add PricillaHQ/pricilla-examples
claude plugin install pricilla@pricilla
claude mcp login plugin:pricilla:pricilla
```

**Codex**

```bash
codex plugin marketplace add PricillaHQ/pricilla-examples
codex plugin add pricilla@pricilla
codex mcp login pricilla
```

**Hermes**

```bash
hermes plugins install PricillaHQ/pricilla-examples --enable
hermes mcp login pricilla
```

**Antigravity CLI**

```bash
agy plugin install https://github.com/PricillaHQ/pricilla-examples
```

After installing it in Antigravity, open `/plugin`, expand pricilla and choose Sign in.

## Connect by signing in

These apps only need the address, not a key:

| App | What to do |
| --- | --- |
| Claude | Add a custom connector in settings and paste the address |
| Claude Code | `claude mcp add --transport http pricilla https://api.pricilla.dev/mcp`, then `claude mcp login pricilla` |
| Codex | `codex mcp add pricilla --url https://api.pricilla.dev/mcp`. It gives you the sign-in page |
| Antigravity app | Under MCP Servers, choose Add MCP Server, then Custom. Paste the address, then press Authenticate |
| Antigravity CLI | `agy mcp add pricilla https://api.pricilla.dev/mcp`. Then type `/mcp`, pick pricilla and choose Authenticate |

A connected app can use the tools below, but it can't open your account page or make keys.

## Connect with a key

Set [a free key](https://pricilla.dev/account) as `PRICILLA_API_KEY` where your agent runs. Then:

| App | What to do |
| --- | --- |
| Claude Code | Copy [mcp.json](mcp.json) to `.mcp.json` in your project, or run the command below |
| VS Code (Copilot) | Copy [mcp.json](mcp.json) to `.mcp.json` in your project |
| Cursor | Copy [cursor.mcp.json](cursor.mcp.json) to `.cursor/mcp.json` in your project |

```bash
claude mcp add --transport http pricilla https://api.pricilla.dev/mcp --header "Authorization: Bearer $PRICILLA_API_KEY"
```

## Things to ask

- "Which shop is cheapest for Tim Tams in Queensland?"
- "Doritos are half price at Coles. Is that a real special?"
- "Is Chobani's protein yoghurt healthier than the regular one?"
- "Find Vegemite 380g at Coles in every state and add it to my list."
- "Get today's prices for my list and tell me what's on special."
- "Show me the price history for Tim Tams in Victoria since January."

## What each tool costs

| Tool | Cost |
| --- | --- |
| `compare_shops`: one product at every shop, and if its special is real | Free, up to 20 products an hour |
| `check_protein`: if a protein product is healthier than its regular version | Free |
| `search`, `catalogue_list`, `catalogue_add`, `catalogue_remove`, `balance`, `coverage` | Free |
| `prices` | A$0.175 for each page of up to 100 products, in every state on your list. Free with `quote_only` |
| `history` | A$0.175 for each page of up to 100 days, in every state |

Your agent can spend your balance, so keep its approval prompt on for `prices` and `history`.
