export type TellerFixCommand =
  | { kind: "empty" }
  | { kind: "fix"; correction: string };

export function parseTellerFixCommand(value: string): TellerFixCommand | null {
  if (/^@teller\s+fix(?:\s*this)?\s*$/i.test(value)) {
    return { kind: "empty" };
  }
  const match = value.match(/^@teller\s+fix(?:\s*this)?\s+([\s\S]+)$/i);
  const correction = match?.[1]?.trim();
  return correction ? { kind: "fix", correction } : null;
}

export type StoryImageCommand =
  | { kind: "image"; prompt: string | null }
  | { kind: "unsupported-option" };

export function parseStoryImageCommand(value: string): StoryImageCommand | null {
  const match = value.match(/^@create-image(?:\s+([\s\S]*))?$/i);
  if (!match) return null;

  const rawArguments = match[1]?.trim() ?? "";
  const localFlag = rawArguments.match(/^--local(?:\s+|$)/i);
  const prompt = localFlag
    ? rawArguments.slice(localFlag[0].length).trim()
    : rawArguments;

  if (prompt.startsWith("--")) return { kind: "unsupported-option" };
  return { kind: "image", prompt: prompt || null };
}

export function isStoryVideoCommand(value: string): boolean {
  return parseStoryVideoCommand(value).kind !== "not-video";
}

export type StoryVideoCommandResult =
  | {
      kind: "command";
      prompt: string;
      firstFrameRef: string | null;
      lastFrameRef: string | null;
    }
  | {
      kind: "invalid";
      reason:
        | "malformed-reference"
        | "missing-frame-reference"
        | "duplicate-frame-reference"
        | "unsupported-option";
    }
  | { kind: "not-video" };

type CommandToken = { value: string; rest: string; quoted: boolean };

function readCommandToken(input: string): CommandToken | null {
  const remaining = input.trimStart();
  if (!remaining) return null;

  const quote = remaining[0];
  if (quote === '"' || quote === "'") {
    let value = "";
    for (let index = 1; index < remaining.length; index += 1) {
      const character = remaining[index];
      if (character === "\\" && index + 1 < remaining.length) {
        const next = remaining[index + 1];
        if (next === quote || next === "\\") {
          value += next;
          index += 1;
          continue;
        }
      }
      if (character === quote) {
        return { value, rest: remaining.slice(index + 1), quoted: true };
      }
      value += character;
    }
    return null;
  }

  let end = 0;
  while (end < remaining.length && !/\s/.test(remaining[end])) end += 1;
  return { value: remaining.slice(0, end), rest: remaining.slice(end), quoted: false };
}

export function parseStoryVideoCommand(value: string): StoryVideoCommandResult {
  const match = value.match(/^\s*@create-video\b([\s\S]*)$/i);
  if (!match) return { kind: "not-video" };

  let remaining = match[1];
  let firstFrameRef: string | null = null;
  let lastFrameRef: string | null = null;

  while (remaining.trimStart().startsWith("--")) {
    const optionToken = readCommandToken(remaining);
    if (!optionToken) return { kind: "invalid", reason: "malformed-reference" };

    const optionMatch = optionToken.value.match(/^(--first|--last)$/i);
    if (!optionMatch) return { kind: "invalid", reason: "unsupported-option" };

    const isFirst = optionMatch[1].toLowerCase() === "--first";
    if ((isFirst && firstFrameRef !== null) || (!isFirst && lastFrameRef !== null)) {
      return { kind: "invalid", reason: "duplicate-frame-reference" };
    }

    const referenceInput = optionToken.rest.trimStart();
    const referenceToken = readCommandToken(referenceInput);
    if (!referenceToken) {
      return {
        kind: "invalid",
        reason: /^["']/.test(referenceInput) ? "malformed-reference" : "missing-frame-reference",
      };
    }
    if (!referenceToken.quoted && referenceToken.value.startsWith("--")) {
      return { kind: "invalid", reason: "missing-frame-reference" };
    }
    const reference = referenceToken.value;

    if (!reference.trim()) return { kind: "invalid", reason: "missing-frame-reference" };
    if (isFirst) firstFrameRef = reference.trim();
    else lastFrameRef = reference.trim();
    remaining = referenceToken.rest;
  }

  return {
    kind: "command",
    prompt: remaining.trim(),
    firstFrameRef,
    lastFrameRef,
  };
}
