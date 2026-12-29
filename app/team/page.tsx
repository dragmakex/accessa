import people from "../../content/people.json";
import Markdown from "react-markdown";
export const metadata = { title: "Our Team" };
export default function Team() {
  return (
    <section className="pad">
      <h1>Our Team</h1>
      <div className="team">
        {people.map((person) => (
          <article key={person.name}>
            <img src={`/img/${person.image}.webp`} alt="" />
            <h3>{person.name}</h3>
            {person.role}
            <details>
              <summary>Profile</summary>
              <Markdown>{person.bio}</Markdown>
            </details>
          </article>
        ))}
      </div>
    </section>
  );
}
