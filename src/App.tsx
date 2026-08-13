/**
 * Tier2 optimized — layered assets (starry / halo / earth) + real HTML text.
 * No whole-section slices; no broken auto-cropped earth-bg.
 */
export default function App() {
  return (
    <div className="relative min-h-screen overflow-x-hidden bg-black text-white">
      {/* Fixed starry sky — page-wide depth */}
      <div
        aria-hidden
        className="pointer-events-none fixed inset-0 z-0 bg-black bg-cover bg-center bg-no-repeat"
        style={{ backgroundImage: "url('/assets/starry-night.png')" }}
      />
      <div
        aria-hidden
        className="pointer-events-none fixed inset-0 z-[1] bg-black/35"
      />

      {/* Header */}
      <header className="absolute inset-x-0 top-0 z-40">
        <div className="mx-auto flex w-full max-w-6xl items-center justify-between px-5 py-5 sm:px-8 sm:py-6 md:px-10 md:py-7">
          <p className="font-sans text-[13px] font-semibold tracking-tight text-white sm:text-sm md:text-[15px]">
            SensCardio Medical
          </p>
          <p className="font-sans text-[11px] font-medium tracking-wide text-slate-300 sm:text-xs md:text-sm">
            lluminating the Heart in 4D
          </p>
        </div>
      </header>

      {/* Hero */}
      <section className="relative z-10 isolate flex min-h-[100svh] flex-col overflow-hidden">
        {/* Layered Earth stack — bottom of hero */}
        <div
          aria-hidden
          className="earth-stack pointer-events-none absolute inset-x-0 bottom-[-8%] z-10 mx-auto h-[58vw] max-h-[720px] min-h-[280px] w-full max-w-5xl sm:bottom-[-10%] sm:h-[52vw] md:h-[560px] lg:h-[640px]"
        >
          <img
            src="/assets/earth-halo.png"
            alt=""
            className="earth-halo absolute inset-0 h-full w-full object-contain object-bottom select-none"
            draggable={false}
          />
          <img
            src="/assets/glowing-earth.png"
            alt=""
            className="earth-body absolute inset-0 h-full w-full object-contain object-bottom select-none"
            draggable={false}
          />
        </div>

        {/* Copy above earth */}
        <div className="relative z-30 mx-auto flex w-full max-w-5xl flex-1 flex-col items-center px-5 pb-[34vh] pt-[20vh] text-center sm:px-8 sm:pb-[36vh] sm:pt-[18vh] md:pt-[16vh]">
          <h1 className="font-serif text-[1.35rem] leading-[1.35] font-medium tracking-[-0.01em] text-white drop-shadow-[0_2px_16px_rgba(0,0,0,0.85)] sm:text-3xl md:text-4xl lg:text-[2.65rem] lg:leading-[1.3]">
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

      {/* About — solid black plate over stars for readability */}
      <section
        id="about"
        className="relative z-20 bg-gradient-to-b from-transparent via-black/90 to-black px-5 pb-28 pt-10 sm:px-8 sm:pt-14 md:pb-36 md:pt-16"
      >
        <div className="mx-auto max-w-2xl text-center">
          <h2 className="font-serif text-2xl font-semibold tracking-[0.2em] text-white uppercase sm:text-3xl md:text-[2rem] md:tracking-[0.24em]">
            About Us
          </h2>

          <p className="mt-8 font-sans text-[15px] leading-7 text-slate-100 sm:mt-10 sm:text-base sm:leading-8 md:text-[17px]">
            Founded in 2024, SensCardio Medical is a privately held,
            venture-backed medical device company based in Boston.
          </p>

          <div className="mx-auto mt-12 flex justify-center sm:mt-14">
            <CatheterIcon />
          </div>

          <p className="mt-12 font-sans text-[15px] leading-7 font-semibold text-white sm:mt-14 sm:text-base sm:leading-8 md:text-[17px]">
            Our team is expanding rapidly. If you would like to be a part of our
            innovative team, please contact us at{' '}
            <a
              href="mailto:info@senscardio.com"
              className="underline decoration-white/35 underline-offset-4 transition-all hover:text-sky-300 hover:decoration-sky-300 hover:drop-shadow-[0_0_10px_rgba(56,189,248,0.55)]"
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
          className="pointer-events-none absolute right-6 bottom-8 h-auto w-11 select-none opacity-90 sm:right-10 sm:bottom-10 sm:w-14 md:right-14 md:bottom-12 md:w-16"
          draggable={false}
        />
      </section>
    </div>
  )
}

/** Clean vector catheter — replaces blurred auto-cut PNG */
function CatheterIcon() {
  return (
    <svg
      viewBox="0 0 360 36"
      className="h-auto w-[min(300px,78vw)] drop-shadow-[0_0_12px_rgba(0,120,255,0.35)] sm:w-[340px] md:w-[380px]"
      aria-hidden
    >
      <defs>
        <linearGradient id="cath-body" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stopColor="#ffffff" stopOpacity="0.55" />
          <stop offset="35%" stopColor="#ffffff" stopOpacity="0.95" />
          <stop offset="100%" stopColor="#f3f7ff" />
        </linearGradient>
        <linearGradient id="cath-blue" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stopColor="#4aa3ff" />
          <stop offset="100%" stopColor="#1a4db8" />
        </linearGradient>
      </defs>
      {/* shaft */}
      <path
        d="M8 18
           C70 18, 140 18, 210 18
           C245 18, 270 17, 292 18
           C305 19, 312 21, 318 20"
        fill="none"
        stroke="url(#cath-body)"
        strokeWidth="2.4"
        strokeLinecap="round"
      />
      {/* distal hub */}
      <rect x="300" y="12" width="42" height="12" rx="3.5" fill="#ffffff" />
      <rect x="304" y="20" width="28" height="4" rx="1.5" fill="url(#cath-blue)" />
      <circle cx="334" cy="18" r="4.2" fill="#000000" />
      <circle
        cx="334"
        cy="18"
        r="5.6"
        fill="none"
        stroke="#ffffff"
        strokeWidth="2"
      />
    </svg>
  )
}
