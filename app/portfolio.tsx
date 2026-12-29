import services from "../content/services.json";
export default function Portfolio({
  standalone = false,
}: {
  standalone?: boolean;
}) {
  const Heading = standalone ? "h1" : "h2";
  return (
    <section id="services" className="portfolio pad">
      <div className="kicker">Service portfolio</div>
      <Heading>Four ways we create value</Heading>
      <p>Practical solutions. Measurable results. Sustainable success.</p>
      <div className="rows">
        {services.map((s, i) => (
          <a href={`/services/${s.slug}/`} key={s.slug}>
            <div>
              <small>0{i + 1}</small>
              <div>
                <h3>{s.name}</h3>
                {s.summary}
              </div>
            </div>
            <div>
              <div>
                <strong>{s.lead}</strong>
                {s.focus}
              </div>
              <span>↗</span>
            </div>
          </a>
        ))}
      </div>
      <a className="textlink" href="/contact/">
        Let’s turn business challenges into tangible results. ↗
      </a>
    </section>
  );
}
