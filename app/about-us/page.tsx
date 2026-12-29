export const metadata = { title: "About Us" };
export default function About() {
  return (
    <section className="pad split">
      <div>
        <h1>About Us</h1>
        <p>
          Founded in Canton Schwyz, ACCESSA advises industrial companies across
          Switzerland, Germany and Austria.
        </p>
        <p>
          Our office is on upper Lake Zurich, with transport links along the
          Zurich–Chur and Lucerne–St. Gallen routes.
        </p>
        <address>
          <strong>ACCESSA GmbH</strong>
          <br />
          Talstrasse 24
          <br />
          8852 Altendorf, SZ
          <br />
          Switzerland
          <br />
          <a href="mailto:info@accessa.ch">info@accessa.ch</a>
        </address>
        <a className="pill" href="/team/">
          Meet our team →
        </a>{" "}
        <a className="textlink" href="/references/">
          References →
        </a>
      </div>
      <a
        className="map"
        href="https://maps.google.com/?q=Talstrasse+24+8852+Altendorf+Switzerland"
      >
        <img
          src="/img/location.svg"
          alt="Regional sketch of ACCESSA on the southern shore of upper Lake Zurich"
        />
        Get directions ↗
      </a>
    </section>
  );
}
