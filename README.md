# AnimeMotion AI — Claude MCP starter

This is a starter **remote MCP server** for Claude. It gives Claude tools to:
- retrieve Hirara's character brief
- create text-to-3D prompts
- create animation storyboards
- produce Unity rig/setup checklists
- draft Indonesian dialogue

## Important limitation

This starter does **not** generate a real 3D model, voice audio, lip-sync data, or MP4 video. It plans those outputs. Real generation requires connecting external services/renderers, some of which may charge money. The server itself has no paid API dependency.

## Deploy

1. Create a GitHub repository and upload these files.
2. In Render, create a new **Web Service** from that repository.
3. Use the included `render.yaml`, or set:
   - Build command: `pip install -r requirements.txt`
   - Start command: `python server.py`
4. Deploy. Copy the HTTPS service URL and append `/mcp` if the host's MCP endpoint uses that path.
5. Test the endpoint before adding it to Claude.

Free hosting availability, sleep behavior, and limits can change. If the host sleeps or blocks long-lived HTTP connections, Claude may fail to connect.

## Add to Claude

In Claude, open **Settings → Connectors → Add custom connector** (wording may vary), choose the web/remote MCP option, and enter the deployed HTTPS MCP URL. Review the permissions and connect.

Claude's remote MCP connector must be publicly reachable over HTTPS. You cannot connect a server that exists only on the iPhone.

## Tools exposed

- `hirara_character_brief`
- `make_character_prompt`
- `make_animation_plan`
- `unity_setup_checklist`
- `write_dialogue`

## Security

Do not put private API keys or passwords in this repository. Only connect a server you control and trust.
