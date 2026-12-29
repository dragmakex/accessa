import "@fontsource-variable/manrope";
import "./site.css";
import Header from "./header";
import type { Metadata } from "next";
export const metadata: Metadata = {
  metadataBase: new URL("https://accessa.ch"),
  title: {
    default: "ACCESSA | Business & Management Consulting",
    template: "%s | ACCESSA",
  },
  description:
    "Hands-on finance and supply chain expertise for industrial companies in Switzerland, Germany and Austria.",
  openGraph: { images: ["/img/slide04.webp"] },
};
export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" data-scroll-behavior="smooth">
      <body>
        <a className="skip" href="#content">
          Skip to content
        </a>
        <Header />
        <main id="content">{children}</main>
        <footer>
          <a href="/">© ACCESSA GmbH</a>
          <a href="/imprint/">Imprint</a>
          <a href="/privacy-policy/">Privacy Policy</a>
          <a href="https://www.linkedin.com/company/accessaconsulting">
            LinkedIn ↗
          </a>
        </footer>
      </body>
    </html>
  );
}
