import areas from "../../content/areas.json";
import Markdown from "react-markdown";
export const metadata = { title: "Areas of Expertise" };
export default function Areas() {
  return (
    <section className="pad">
      <h1>Areas of Expertise</h1>
      <div className="grid">
        {areas.map((a) => (
          <article className="area" key={a.title}>
            <img src={`/img/${a.image}.webp`} alt="" />
            <h2>{a.title}</h2>
            <div
              className="scroll"
              role="region"
              tabIndex={0}
              aria-label={a.title}
            >
              <Markdown>{a.text}</Markdown>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
