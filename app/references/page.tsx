export const metadata = { title: "References" };
const clients = [
  ["TE Connectivity", "te"],
  ["Autokabel Voltaire", "voltaira"],
  ["C&E Fein", "fein"],
  ["iwis mechatronics", "iwis"],
  ["Carl Zeiss Vision GmbH", "zeiss"],
];
export default function References() {
  return (
    <section className="pad">
      <h1>References</h1>
      <div className="logos">
        {clients.map(([name, logo]) => (
          <img key={logo} alt={name} src={`/img/${logo}.png`} />
        ))}
      </div>
    </section>
  );
}
