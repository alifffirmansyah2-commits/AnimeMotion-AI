from mcp.server.fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import JSONResponse

mcp = FastMCP("AnimeMotion-AI")

@mcp.custom_route("/", methods=["GET"])
async def health_check(request: Request):
    return JSONResponse({
        "status": "ok",
        "service": "AnimeMotion-AI"
    })

@mcp.tool()
def hirara_character_brief():
    return {
        "name": "Hirara",
        "style": "Realistic 3D anime fantasy",
        "hair": "Long lavender hair",
        "eyes": "Violet",
        "outfit": "White and lavender fantasy dress"
    }

@mcp.tool()
def make_character_prompt():
    return (
        "A beautiful 3D anime fantasy girl named Hirara, "
        "long lavender hair, violet eyes, elegant white and "
        "lavender dress, full body, friendly expression."
    )

@mcp.tool()
def make_animation_plan(action: str):
    return {
        "character": "Hirara",
        "action": action,
        "style": "Smooth 3D animation"
    }

@mcp.tool()
def unity_setup_checklist():
    return [
        "Prepare 3D character model",
        "Create humanoid rig",
        "Import model into Unity",
        "Configure animations",
        "Add lip sync"
    ]

@mcp.tool()
def write_dialogue(text: str):
    return {
        "character": "Hirara",
        "dialogue": text,
        "language": "Indonesian"
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
