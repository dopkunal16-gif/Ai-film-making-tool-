# AI Filmmaking Toolkit

An experimental open-source assistant for independent filmmakers, cinematographers, and small production teams.

It currently offers three Claude-powered workflows:

- **Scene Breakdown** — identify story beats, characters, props, continuity risks, and production considerations.
- **Shot List Generator** — create a practical shot list with framing, movement, lens suggestions, composition, lighting ideas, and continuity notes.
- **Screenplay Feedback** — receive structured feedback on character intention, subtext, pacing, dialogue, and visual storytelling.

## Project status

Early-stage prototype. Contributions, testing, and feature suggestions are welcome. This project is not affiliated with Anthropic or Adobe.

## Requirements

- Python 3.10+
- An Anthropic API key with API access
- Internet connection for Claude API requests

## Run locally

```bash
git clone https://github.com/YOUR-USERNAME/ai-filmmaking-toolkit.git
cd ai-filmmaking-toolkit

python -m venv .venv
source .venv/bin/activate  # macOS / Linux
# On Windows: .venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

Paste your Anthropic API key into the app's sidebar. You can also set it as an environment variable:

```bash
export ANTHROPIC_API_KEY="your-api-key"
```

Never publish your API key, `.env` file, or credentials in a public repository.

## Current features

| Feature | What it does |
|---|---|
| Scene Breakdown | Breaks a scene into dramatic and production elements |
| Shot List Generator | Suggests motivated camera coverage and lighting approaches |
| Screenplay Feedback | Gives structured, constructive script notes |
| Markdown export | Downloads generated notes for further editing |

## Roadmap

- [ ] Save and organize multiple projects
- [ ] Export shot lists as CSV
- [ ] Add scene-by-scene production breakdown
- [ ] Add storyboard prompt generation
- [ ] Add DaVinci Resolve / Premiere Pro workflow helpers
- [ ] Add provider-independent model support
- [ ] Add tests and community-contributed templates

## Contributing

Issues and pull requests are welcome. Please include a clear description, steps to reproduce bugs, and example inputs that do not contain private or copyrighted production material.

## Privacy and API usage

Scene text is sent to Anthropic only when you press **Generate with Claude**. The app does not include analytics or a project database. Review Anthropic's API terms and privacy documentation before sending confidential scripts or client material.

## License

MIT. See [LICENSE](LICENSE).
