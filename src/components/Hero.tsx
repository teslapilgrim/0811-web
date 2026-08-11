import { Suspense, lazy } from 'react'
import { ChevronDown } from 'lucide-react'

const InteractiveGlobe = lazy(() =>
  import('./InteractiveGlobe').then((m) => ({ default: m.InteractiveGlobe })),
)

export function Hero() {
  return (
    <section className="relative min-h-[100svh] overflow-hidden bg-black">
      {/* 3D interactive globe (Northern Hemisphere, drag / zoom / auto-spin) */}
      <div className="absolute inset-x-0 top-[8%] bottom-0 z-0 md:top-[4%]">
        <Suspense
          fallback={
            <div className="flex h-full w-full items-center justify-center">
              <div className="h-48 w-48 animate-pulse rounded-full bg-[radial-gradient(circle,rgba(0,102,255,0.25),transparent_70%)]" />
            </div>
          }
        >
          <InteractiveGlobe />
        </Suspense>
      </div>

      {/* Very light top fade only — do not obscure the globe */}
      <div
        aria-hidden
        className="pointer-events-none absolute inset-x-0 top-0 z-[1] h-24 bg-gradient-to-b from-black/50 to-transparent md:h-28"
      />

      {/* Typography — pointer-events none so globe stays interactive underneath */}
      <div className="pointer-events-none relative z-30 mx-auto flex min-h-[100svh] max-w-5xl flex-col items-center px-5 pt-[14vh] text-center sm:px-8 md:pt-[12vh]">
        <h1 className="animate-fade-up font-serif text-[1.9rem] leading-[1.18] font-medium tracking-[-0.015em] text-white [text-shadow:0_0_24px_rgba(0,0,0,0.9),0_2px_12px_rgba(0,0,0,0.85)] sm:text-5xl md:text-6xl lg:text-[4.4rem]">
          Illuminating the Heart in 4D
        </h1>

        <p
          className="animate-fade-up mt-4 max-w-3xl font-sans text-[12.5px] leading-snug font-semibold text-white [text-shadow:0_0_10px_rgba(0,0,0,1),0_2px_6px_rgba(0,0,0,1)] sm:mt-5 sm:text-[15px] md:text-lg lg:text-[1.2rem]"
          style={{ animationDelay: '100ms' }}
        >
          Next-Gen 4D-ICE Catheters: Redefining Electrophysiology
          <br className="hidden sm:block" />
          {' '}and Structural Heart Care
        </p>

        <p
          className="animate-fade-up mt-4 font-sans text-[13px] font-bold tracking-wide text-white [text-shadow:0_0_10px_rgba(0,0,0,1),0_2px_6px_rgba(0,0,0,1)] sm:mt-5 sm:text-base md:text-lg"
          style={{ animationDelay: '200ms' }}
        >
          Global Debut&nbsp;&nbsp;•&nbsp;&nbsp;Early 2027
        </p>

        <div className="flex-1" />
      </div>

      {/* Curved horizon + chevron */}
      <div className="pointer-events-none absolute inset-x-0 bottom-0 z-40">
        <svg
          viewBox="0 0 1000 72"
          preserveAspectRatio="none"
          className="mx-auto h-14 w-full max-w-4xl md:h-[4.5rem]"
          aria-hidden
        >
          <defs>
            <linearGradient id="horizon-glow" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stopColor="#0066FF" stopOpacity="0" />
              <stop offset="50%" stopColor="#00D2FF" stopOpacity="0.95" />
              <stop offset="100%" stopColor="#0066FF" stopOpacity="0" />
            </linearGradient>
          </defs>
          <path
            d="M0 8 Q500 68 1000 8"
            fill="none"
            stroke="url(#horizon-glow)"
            strokeWidth="1.4"
          />
          <path
            d="M0 8 Q500 68 1000 8 L1000 72 L0 72 Z"
            fill="url(#horizon-glow)"
            opacity="0.14"
          />
        </svg>

        <a
          href="#overview"
          className="pointer-events-auto absolute bottom-2 left-1/2 flex -translate-x-1/2 text-white/65 transition-colors hover:text-accent-cyan md:bottom-3"
          aria-label="Scroll to company overview"
        >
          <ChevronDown className="animate-float-bounce h-5 w-5" strokeWidth={1.5} />
        </a>
      </div>
    </section>
  )
}
