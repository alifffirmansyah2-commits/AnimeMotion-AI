import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "AnimeMotion AI",
    instructions=(
        "You are AnimeMotion AI, a creative assistant for planning 3D anime animations. "
        "Help create character briefs, dialogue, animation timelines, and Unity implementation plans. "
        "Do not claim to have rendered or exported a 3D model or video unless an external renderer is actually connected."
    ),
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "10000")),
)

DEFAULT_CHARACTER = {
    "name": "Hirara",
    "presentation": "female anime fantasy character",
    "hair": "long lavender-purple hair",
    "eyes": "violet eyes",
    "outfit": "elegant white and lavender fantasy dress with crystal ornaments",
    "visual_style": "high-quality 3D anime game character",
    "rig": "Humanoid rig with facial blendshapes, finger bones, hair secondary bones, and skirt bones",
}

@mcp.tool()
def hirara_character_brief() -> dict:
    """Return the current canonical 3D character brief for Hirara."""
    return DEFAULT_CHARACTER

@mcp.tool()
def make_character_prompt(
    name: str = "Hirara",
    extra_details: str = "full-body symmetrical A-pose, neutral studio lighting, clean background"
) -> str:
    """Create a text-to-3D prompt for Hirara or another anime character."""
    return (
        f"Create a production-ready {DEFAULT_CHARACTER['visual_style']} named {name}. "
        f"She has {DEFAULT_CHARACTER['hair']}, {DEFAULT_CHARACTER['eyes']}, and "
        f"{DEFAULT_CHARACTER['outfit']}. Preserve clear humanoid proportions, readable silhouette, "
        f"separate hair and clothing meshes where practical, clean topology, and animation-ready geometry. "
        f"{extra_details}. Avoid text, logos, extra limbs, fused fingers, and hidden hands."
    )

@mcp.tool()
def make_animation_plan(
    dialogue: str = "Halo semuanya! Selamat datang di channel aku. Hari ini kita akan membuat animasi AI yang keren!",
    voice_style: str = "Cute & Natural, feminine Indonesian voice",
    motion: str = "wave hello"
) -> dict:
    """Create a storyboard and timing plan for a talking 3D anime character."""
    return {
        "character": "Hirara",
        "visual_style": DEFAULT_CHARACTER["visual_style"],
        "dialogue": dialogue,
        "voice_direction": voice_style,
        "main_motion": motion,
        "timeline": [
            {"time": "0.0-1.0s", "action": "Idle pose, gentle breathing, look toward camera"},
            {"time": "1.0-2.0s", "action": "Raise right forearm and begin a friendly wave"},
            {"time": "2.0-5.0s", "action": "Speak dialogue with audio-driven visemes and subtle head motion"},
            {"time": "throughout speech", "action": "Blink naturally; keep wave motion gentle"},
            {"time": "final 1.0s", "action": "Smile, lower hand, return to idle"},
        ],
        "technical_notes": [
            "Use a Humanoid Animator Controller with Idle and Wave states.",
            "Drive mouth blendshapes from phoneme/viseme timestamps, not random mouth motion.",
            "Use separate secondary bones for long hair and skirt motion.",
            "Keep the camera and lighting consistent for video export.",
        ],
        "export_target": "MP4, 1080x1920 vertical, 30 fps",
    }

@mcp.tool()
def unity_setup_checklist() -> list:
    """Return the Unity asset and rig checklist for importing Hirara."""
    return [
        "Prepare Hirara as FBX or VRM with a clean A-pose or T-pose.",
        "Verify Humanoid bone mapping: Hips, Spine, Chest, Neck, Head, arms, hands, legs, feet.",
        "Add finger bones for expressive waving.",
        "Add facial blendshapes: A, I, U, E, O, Blink, Smile.",
        "Add secondary bones for long hair and skirt panels.",
        "Create Animator parameters: Wave (Trigger), Talking (Bool), Happy (Bool).",
        "Create Idle, Wave, Talking, and Walk clips.",
        "Test deformation at shoulders, elbows, wrists, hips, and knees.",
        "Export and test on an iPhone-targeted Unity build.",
    ]

@mcp.tool()
def write_dialogue(
    topic: str = "introducing an AI animation channel",
    tone: str = "cheerful, warm, cute",
    duration_seconds: int = 15
) -> str:
    """Write a short Indonesian dialogue suitable for Hirara to speak."""
    seconds = max(5, min(duration_seconds, 60))
    return (
        f"Write an Indonesian spoken script for Hirara about: {topic}. "
        f"Tone: {tone}. Target duration: about {seconds} seconds. "
        "Use natural conversational Indonesian, short sentences, and punctuation that supports TTS pauses. "
        "Return only the spoken dialogue."
    )

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
