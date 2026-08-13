/**
 * SensCardio — starry sky + single clean transparent Earth PNG.
 * No earth-halo layer (it still had baked "Global Debut" cutout text).
 */
export default function App() {
  return (
    <div className="relative min-h-screen overflow-x-hidden bg-black text-white">
      <div
        aria-hidden
        className="pointer-events-none fixed inset-0 z-0 bg-black bg-cover bg-center bg-no-repeat"
        style={{ backgroundImage: "url('/assets/starry-night.png')" }}
      />
      <div
        aria-hidden
        className="pointer-events-none fixed inset-0 z-[1] bg-black/30"
      />

      <header className="absolute inset-x-0 top-0 z-40">
        <div className="mx-auto flex w-full max-w-6xl items-center justify-between px-5 py-5 sm:px-8 sm:py-6 md:px-10 md:py-7">
          <p className="font-sans text-[13px] font-semibold tracking-tight text-white sm:text-sm md:text-[15px]">
            SensCardio Medical
          </p>
          <p className="font-sans text-[11px] font-medium tracking-wide text-slate-300 sm:text-xs md:text-sm">
            Illuminating the Heart in 4D
          </p>
        </div>
      </header>

      {/* overflow-hidden clips earth so it cannot create page scrollbars */}
      <section className="relative z-10 flex min-h-[100svh] flex-col overflow-hidden">
        <div
          aria-hidden
          className="pointer-events-none absolute inset-x-0 bottom-0 z-10 flex justify-center"
        >
          <img
            src="/assets/glowing-earth.png?v=12"
            alt=""
            className="h-auto w-full max-w-[920px] origin-bottom scale-105 select-none sm:max-w-[980px] md:max-w-[1040px] lg:max-w-[1120px]"
            draggable={false}
          />
        </div>

        <div className="relative z-30 mx-auto flex w-full max-w-5xl flex-1 flex-col items-center px-5 pb-[42vh] pt-[16vh] text-center sm:px-8 sm:pb-[44vh] sm:pt-[14vh] md:pb-[46vh] md:pt-[12vh]">
          <h1 className="font-serif text-[1.35rem] leading-[1.35] font-medium tracking-[-0.01em] text-white drop-shadow-[0_2px_16px_rgba(0,0,0,0.9)] sm:text-3xl md:text-4xl lg:text-[2.65rem] lg:leading-[1.3]">
            Next-Gen 4D-ICE Catheters: Redefining
            <br className="hidden sm:block" />
            <span className="sm:hidden"> </span>
            Electrophysiology and Structural Heart Care
          </h1>

          <p className="debut-glow mt-6 font-serif text-2xl font-semibold tracking-wide text-white sm:mt-8 sm:text-3xl md:text-4xl lg:text-[2.75rem]">
            Global Debut · Early 2027
          </p>
        </div>
      </section>

      <section
        id="about"
        className="relative z-20 bg-gradient-to-b from-black/85 via-black to-black px-5 pb-28 pt-10 sm:px-8 sm:pt-14 md:pb-36 md:pt-16"
      >
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="font-serif text-2xl font-semibold tracking-[0.2em] text-white uppercase sm:text-3xl md:text-[2rem] md:tracking-[0.24em]">
            About Us
          </h2>

          <p className="mt-8 font-sans text-[15px] leading-7 text-slate-100 sm:mt-10 sm:text-base sm:leading-8 md:text-[17px]">
            Founded in 2024, SensCardio Medical is a privately held,
            venture-backed medical device company based in Boston.
          </p>

          <div className="mx-auto mt-10 flex justify-center sm:mt-12">
            <img
              src="/assets/catheter-icon.png?v=4"
              alt=""
              className="h-auto w-[min(148px,38vw)] max-w-full object-contain select-none sm:w-[160px] md:w-[172px]"
              draggable={false}
            />
          </div>

          <p className="mt-12 font-sans text-[15px] leading-7 font-semibold text-white sm:mt-14 sm:text-base sm:leading-8 md:text-[17px]">
            Our team is expanding rapidly. If you would like to be a part of our
            innovative team, please contact us at{' '}
            <a
              href="mailto:info@senscardio.com"
              className="underline decoration-white/35 underline-offset-4 transition-colors hover:text-sky-300 hover:decoration-sky-300"
            >
              info@senscardio.com
            </a>
            .
          </p>
        </div>

        <img
          src="/assets/sparkle-icon.png"
          alt=""
          aria-hidden
          className="pointer-events-none absolute right-6 bottom-8 h-auto w-12 select-none sm:right-10 sm:bottom-10 sm:w-14 md:right-14 md:bottom-12 md:w-16"
          draggable={false}
        />
      </section>
    </div>
  )
}
