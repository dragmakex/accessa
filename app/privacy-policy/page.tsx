import { readFileSync } from "node:fs";
import Markdown from "react-markdown";
export const metadata = { title: "Privacy Policy" };
export default function Legal() {
  return (
    <article className="pad legal">
      <Markdown>{readFileSync("content/privacy-policy.md", "utf8")}</Markdown>
    </article>
  );
}
