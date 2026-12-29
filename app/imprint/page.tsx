import { readFileSync } from "node:fs";
import Markdown from "react-markdown";
export const metadata = { title: "Imprint" };
export default function Legal() {
  return (
    <article className="pad legal">
      <Markdown>{readFileSync("content/imprint.md", "utf8")}</Markdown>
    </article>
  );
}
