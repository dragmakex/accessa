export const metadata = { title: "Contact" };
export default function Contact() {
  return (
    <section className="pad">
      <form action="https://formspree.io/f/xayravby" method="post">
        <h1>Contact</h1>
        <label>
          Name
          <input name="name" autoComplete="name" required />
        </label>
        <label>
          Email
          <input type="email" name="mail" autoComplete="email" required />
        </label>
        <label>
          Subject
          <input name="title" required />
        </label>
        <label>
          Message
          <textarea rows={5} name="message" required />
        </label>
        <button className="pill">Send message ↗</button>
      </form>
    </section>
  );
}
