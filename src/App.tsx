/**
 * Tier2 refactor — real HTML text + 3 visual-only assets.
 * No whole-section slices with baked-in copy.
 */
export default function App() {
  return (
    <div className="relative min-h-screen overflow-x-hidden bg-[#000000] text-white">
      {/* Header */}
      <header className="absolute inset-x-0 top-0 z-30">
        <div className="mx-auto flex w-full max-w-6xl items-center justify-between px-5 py-5 sm:px-8 sm:py-6 md:px-10 md:py-7">
          <p className="font-sans text-[13px] font-semibold tracking-tight text-white sm:text-sm md:text-[15px]">
            SensCardio Medical
          </p>
          <p className="font-sans text-[11px] font-medium tracking-wide text-white/90 sm:text-xs md:text-sm">
            lluminating the Heart in 4D
          </p>
        </div>
      </header>

      {/* Hero */}
      <section className="relative isolate min-h-[100svh] bg-[#000000]">
        <img
          src="/assets/earth-bg.png"
          alt=""
          aria-hidden
          className="pointer-events-none absolute inset-x-0 bottom-0 z-0 h-[78%] w-full object-cover object-bottom select-none sm:h-[82%] md:h-[88%]"
          draggable={false}
        />
        {/* Soft top space so header stays readable */}
        <div
          aria-hidden
          className="pointer-events-none absolute inset-x-0 top-0 z-[1] h-28 bg-gradient-to-b from-black via-black/70 to-transparent"
        />

        <div className="relative z-10 mx-auto flex min-h-[100svh] max-w-5xl flex-col items-center px-5 pb-[28vh] pt-[22vh] text-center sm:px-8 sm:pb-[30vh] sm:pt-[20vh] md:pt-[18vh]">
          <h1 className="font-serif text-[1.35rem] leading-[1.35] font-medium tracking-[-0.01em] text-white sm:text-3xl md:text-4xl lg:text-[2.65rem] lg:leading-[1.3]">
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

      {/* About */}
      <section
        id="about"
        className="relative bg-[#000000] px-5 pb-28 pt-16 sm:px-8 sm:pt-20 md:pb-36 md:pt-24"
      >
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="font-serif text-2xl font-semibold tracking-[0.18em] text-white uppercase sm:text-3xl md:text-[2rem] md:tracking-[0.22em]">
            About Us
          </h2>

          <p className="mt-8 font-sans text-[15px] leading-7 font-normal text-white sm:mt-10 sm:text-base sm:leading-8 md:text-[17px]">
            Founded in 2024, SensCardio Medical is a privately held,
            venture-backed medical device company based in Boston.
          </p>

          <div className="mx-auto mt-12 flex justify-center sm:mt-14">
            <img
              src="/assets/catheter-icon.png"
              alt=""
              className="h-auto w-[min(280px,70vw)] select-none sm:w-[320px] md:w-[360px]"
              draggable={false}
            />
          </div>

          <p className="mt-12 font-sans text-[15px] leading-7 font-semibold text-white sm:mt-14 sm:text-base sm:leading-8 md:text-[17px]">
            Our team is expanding rapidly. If you would like to be a part of our
            innovative team, please contact us at{' '}
            <a
              href="mailto:info@senscardio.com"
              className="underline decoration-white/40 underline-offset-4 transition-colors hover:text-sky-300 hover:decoration-sky-300"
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
