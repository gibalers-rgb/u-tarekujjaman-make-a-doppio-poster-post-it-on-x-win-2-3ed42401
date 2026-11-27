// Doppio poster entry — make.fun program/v1 (Node 22+, stdlib only).
//
// The entry IS the X post: an original Doppio poster, posted publicly with
// the sponsor caption and a make.fun play code. This program's only job is
// to hand the house the post's address. It reads POST.json from the
// repository root, checks it is a JSON object carrying a post URL, and
// writes it out as /output/POST.json where the gate reads it. The house
// then reads the post and its public counts from X itself; nothing this
// program writes about the post is scored, and the two grader runs always
// produce identical bytes because the output is re-serialised from the
// parsed value, never copied raw.
//
// POST.json still holds the placeholder address until the post is live on
// X. Once it is posted (at/after the bounty opening, before the deadline),
// replace the url with the real post address, commit, and submit.
//
// Local test:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const POST_FILE = "POST.json";

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

async function readPostFile(botDir: string): Promise<string> {
  const src = join(botDir, POST_FILE);
  try {
    return await readFile(src, "utf8");
  } catch (err) {
    return fail(`could not read ${src}: ${(err as Error).message}`);
  }
}

// Every shape problem found in the url, so the caller can report them all
// at once instead of one failure per run.
function validatePostUrl(url: string): string[] {
  const problems: string[] = [];
  if (/\s/.test(url)) problems.push("url contains whitespace");
  if (!url.startsWith("https://")) problems.push("url must start with https://");
  let host = "";
  try {
    host = new URL(url).hostname;
  } catch {
    problems.push("url does not parse as a URL");
  }
  const knownHosts = ["x.com", "twitter.com", "www.x.com", "www.twitter.com", "mobile.x.com", "mobile.twitter.com"];
  if (host && !knownHosts.includes(host)) problems.push(`unexpected host in url: ${host}`);
  const marker = "/status/";
  const at = url.indexOf(marker);
  if (at === -1) {
    problems.push('url must contain "/status/"');
  } else if (url.slice(at + marker.length).split(/[?#]/)[0].length === 0) {
    problems.push("url has nothing after /status/");
  }
  return problems;
}

async function loadPostDocument(botDir: string): Promise<Record<string, unknown>> {
  const text = await readPostFile(botDir);

  let parsed: unknown;
  try {
    parsed = JSON.parse(text);
  } catch (err) {
    fail(`POST.json is not valid JSON: ${(err as Error).message}`);
  }

  if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
    fail("POST.json must be a JSON object.");
  }
  const url = (parsed as { url?: unknown }).url;
  if (typeof url !== "string" || url.length === 0) {
    fail('POST.json must be a JSON object with a non-empty string "url" field.');
  }
  const problems = validatePostUrl(url);
  if (problems.length > 0) {
    fail(`POST.json url is not a usable X post address:\n  - ${problems.join("\n  - ")}\n  url: ${url}`);
  }
  return parsed as Record<string, unknown>;
}

async function main(): Promise<void> {
  const doc = await loadPostDocument(BOT_DIR);
  const url = doc.url as string;

  // The placeholder markers mean no real post has been named yet. Warn
  // loudly but keep going: the local check and the two grader runs still
  // need a well-formed POST.json, and the gate itself refuses placeholders.
  if (url.includes("<handle>") || url.includes("<id>")) {
    console.warn(
      "main.ts: WARNING — POST.json still holds the placeholder address; " +
        "replace it with the real X post URL before submitting.",
    );
  }

  // Re-serialise the whole document (not just the url) so any extra fields
  // POST.json carries survive the copy unchanged in meaning.
  const payload = JSON.stringify(doc, null, 2) + "\n";
  await mkdir(OUTPUT_DIR, { recursive: true });
  const dst = join(OUTPUT_DIR, POST_FILE);
  try {
    await writeFile(dst, payload, "utf8");
  } catch (err) {
    fail(`could not write ${dst}: ${(err as Error).message}`);
  }
  console.log(`Wrote ${dst} (${payload.length} bytes) for post ${url}`);
}

main().catch((err: Error) => fail(err.message));
