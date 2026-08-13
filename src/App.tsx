/**
 * Tier2 — pixel-faithful static page from design.png / 静态图.png.
 * Hero + About are exact crops. No globe.gl / no rotation.
 */
export default function App() {
  return (
    <div className="min-h-screen bg-black text-white">
      <main className="mx-auto w-full">
        <section aria-label="Hero">
          <img
            src="/assets/hero-exact.png"
            alt="SensCardio Medical. Next-Gen 4D-ICE Catheters: Redefining Electrophysiology and Structural Heart Care. Global Debut · Early 2027. lluminating the Heart in 4D."
            className="block h-auto w-full select-none"
            draggable={false}
          />
        </section>

        <section aria-label="About us" className="relative">
          <img
            src="/assets/about-exact.png"
            alt="ABOUT US. Founded in 2024, SensCardio Medical is a privately held, venture-backed medical device company based in Boston. Our team is expanding rapidly. If you would like to be a part of our innovative team, please contact us at info@senscardio.com."
            className="block h-auto w-full select-none"
            draggable={false}
          />

          <a
            href="mailto:info@senscardio.com"
            className="absolute right-[14%] bottom-[20%] h-[5%] w-[32%] max-w-[320px] rounded-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-sky-400/70"
            aria-label="Email info@senscardio.com"
            title="info@senscardio.com"
          />
        </section>
      </main>
    </div>
  )
}
