import services from "../../../content/services.json";
import { notFound } from "next/navigation";
export function generateStaticParams() {
  return services.map(({ slug }) => ({ slug }));
}
type Props = { params: Promise<{ slug: string }> };
async function service({ params }: Props) {
  const { slug } = await params;
  return services.find((s) => s.slug === slug) ?? notFound();
}
export async function generateMetadata(props: Props) {
  const s = await service(props);
  return { title: s.name, description: s.summary };
}
function List({ items }: { items: { title: string; text: string }[] }) {
  return (
    <ul>
      {items.map((item) => (
        <li key={item.text}>
          {item.title && <h3>{item.title}</h3>}
          {item.text}
        </li>
      ))}
    </ul>
  );
}
export default async function Detail(props: Props) {
  const s = await service(props);
  return (
    <>
      <article className="pad split detail" id="overview">
        <div>
          <a className="back" href="/services/">
            ← Back to services
          </a>
          <div className="kicker">{s.tag}</div>
          <h1>{s.name}</h1>
          {s.intro.map((t) => (
            <p key={t}>{t}</p>
          ))}
          <a className="pill" href="#scope">
            {s.label} ↓
          </a>
        </div>
        <img className="front" src={`/img/${s.front}.webp`} alt="" />
      </article>
      <section id="scope" className="pad scope">
        <img
          className="moving"
          src={`/img/${s.back}.webp`}
          alt=""
          loading="lazy"
        />
        <div className="pane">
          <a className="back" href="#overview">
            ↑ Back to overview
          </a>
          <div className="kicker">{s.name}</div>
          <h2>{s.heading}</h2>
          <List items={s.items} />
          {s.notes.map((t) => (
            <p key={t}>{t}</p>
          ))}
          {s.extra.map((g) => (
            <section key={g.title}>
              <h2>{g.title}</h2>
              <List items={g.items} />
            </section>
          ))}
          <a className="pill" href="/contact/">
            Contact us ↗
          </a>
        </div>
      </section>
    </>
  );
}
