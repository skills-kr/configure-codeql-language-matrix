#!/usr/bin/env python3
"""Update workflows for configure-codeql-language-matrix."""
import pathlib, re

BASE = pathlib.Path(__file__).resolve().parent
WORKFLOW_DIR = BASE / ".github" / "workflows"

# Name translations for workflow names
NAME_MAP = {
    "name: Step 0, Welcome": "name: 단계 0, 환영",
    "name: Step 1, Add a language matrix to your CodeQL workflow file": "name: 단계 1, CodeQL 워크플로우 파일에 언어 매트릭스 추가",
    "name: Step 2, Have autobuild run only when needed": "name: 단계 2, 필요할 때만 autobuild 실행",
    "name: Check current step number": "name: 현재 단계 번호 확인",
    "name: On start": "name: 시작 시",
    "name: On Add Strategy": "name: Strategy 추가 시",
    "name: On Add Autobuild": "name: Autobuild 추가 시",
}

# Workshop tracker event templates
TRACKER_START = """
      - name: Workshop Tracker에 시작 보고
        continue-on-error: true
        run: |
          CONFIG=$(cat .github/workshop-config.json)
          SESSION_ID=$(echo "$CONFIG" | jq -r '.sessionId')
          TRACK=$(echo "$CONFIG" | jq -r '.track')
          API_URL=$(echo "$CONFIG" | jq -r '.apiUrl')
          curl -s -X POST "$API_URL" \\
            -H "Content-Type: application/json" \\
            -d "{\\"sessionId\\":\\"$SESSION_ID\\",\\"type\\":\\"start\\",\\"step\\":0,\\"description\\":\\"start exercise\\",\\"username\\":\\"${{ github.actor }}\\",\\"repo\\":\\"${{ github.repository }}\\",\\"track\\":\\"$TRACK\\",\\"runId\\":\\"${{ github.run_id }}\\"}" || true
"""

TRACKER_STEP1 = """
      - name: Workshop Tracker에 단계 보고
        continue-on-error: true
        run: |
          CONFIG=$(cat .github/workshop-config.json)
          SESSION_ID=$(echo "$CONFIG" | jq -r '.sessionId')
          TRACK=$(echo "$CONFIG" | jq -r '.track')
          API_URL=$(echo "$CONFIG" | jq -r '.apiUrl')
          curl -s -X POST "$API_URL" \\
            -H "Content-Type: application/json" \\
            -d "{\\"sessionId\\":\\"$SESSION_ID\\",\\"type\\":\\"step\\",\\"step\\":1,\\"description\\":\\"language matrix\\",\\"username\\":\\"${{ github.actor }}\\",\\"repo\\":\\"${{ github.repository }}\\",\\"track\\":\\"$TRACK\\",\\"runId\\":\\"${{ github.run_id }}\\"}" || true
"""

TRACKER_END = """
      - name: Workshop Tracker에 완료 보고
        continue-on-error: true
        run: |
          CONFIG=$(cat .github/workshop-config.json)
          SESSION_ID=$(echo "$CONFIG" | jq -r '.sessionId')
          TRACK=$(echo "$CONFIG" | jq -r '.track')
          API_URL=$(echo "$CONFIG" | jq -r '.apiUrl')
          curl -s -X POST "$API_URL" \\
            -H "Content-Type: application/json" \\
            -d "{\\"sessionId\\":\\"$SESSION_ID\\",\\"type\\":\\"end\\",\\"step\\":2,\\"description\\":\\"exercise complete\\",\\"username\\":\\"${{ github.actor }}\\",\\"repo\\":\\"${{ github.repository }}\\",\\"track\\":\\"$TRACK\\",\\"runId\\":\\"${{ github.run_id }}\\"}" || true
"""

def process_workflow(filepath: pathlib.Path):
    content = filepath.read_text(encoding="utf-8")
    original = content

    # Translate names
    for old, new in NAME_MAP.items():
        content = content.replace(old, new)

    # Add tracker events based on workflow file
    name = filepath.name
    if name == "0-welcome.yml":
        # Add start event at end of on_start job
        content = content.rstrip() + "\n" + TRACKER_START
    elif name == "1-codeql-language-matrix.yml":
        # Add step event at end of on_add_strategy job
        content = content.rstrip() + "\n" + TRACKER_STEP1
    elif name == "2-codeql-autobuild.yml":
        # Add end event at end of on_add_autobuild job
        content = content.rstrip() + "\n" + TRACKER_END

    if content != original:
        filepath.write_text(content, encoding="utf-8")
        print(f"  ✅ {filepath.name}")
    else:
        print(f"  ⏭️  {filepath.name} (no changes)")

def main():
    for wf in sorted(WORKFLOW_DIR.glob("*.yml")):
        process_workflow(wf)

if __name__ == "__main__":
    main()
