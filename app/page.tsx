import Hero from "./hero";
import Portfolio from "./portfolio";
export default function Home() {
  return (
    <>
      <Hero />
      <section className="pad split">
        <div>
          <div className="kicker">Finance　|　Supply Chain</div>
          <h2>Hands-on expertise for industrial companies</h2>
        </div>
        <div>
          <p>
            We help medium-sized businesses implement change, strengthen
            organisational capabilities and achieve sustainable performance
            improvements.
          </p>
          <strong>Four ways to support. One practical delivery mindset.</strong>
        </div>
      </section>
      <Portfolio />
    </>
  );
}
