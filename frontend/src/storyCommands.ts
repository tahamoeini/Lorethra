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
  return /^@create-video\b/i.test(value);
}
