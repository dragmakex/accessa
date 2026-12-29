export const metadata = { title: "Our Approach" };
const steps = [
  ["Understand", "Clarify business needs, context and priorities."],
  ["Design", "Agree practical solutions and measurable objectives."],
  ["Deliver", "Work alongside teams and take action."],
  ["Sustain", "Transfer knowledge and embed improvements."],
];
export default function Approach() {
  return (
    <section className="pad split">
      <div>
        <h1>Our Approach</h1>
        <p>Practical solutions. Measurable results. Sustainable success.</p>
        {steps.map(([title, text], i) => (
          <div key={title} className="step">
            <small>0{i + 1}</small>
            <div>
              <h3>{title}</h3>
              {text}
            </div>
          </div>
        ))}
        <a className="pill" href="/services/">
          Explore our services →
        </a>
      </div>
      <img className="front" alt="" src="/img/slide02.webp" />
    </section>
  );
}
