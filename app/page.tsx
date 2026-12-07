import Nav from "@/components/Nav";
import Hero from "@/components/Hero";

/**
 * Current scope: first screen only.
 * Other sections are built and kept in /components (Manifesto, About, Towel,
 * Treatments, Therapists, Reviews, Booking, Footer) — import them here to switch on.
 */
export default function Page() {
  return (
    <>
      <Nav />
      <main>
        <Hero />
      </main>
    </>
  );
}
