import { ArrowRight, Sparkle } from 'lucide-react'

const TEAM = [
  { name: 'Alex', color: 'from-[#2a5a9a] to-[#0d2a55]' },
  { name: 'Jordan', color: 'from-[#0066FF] to-[#003d99]' },
  { name: 'Sam', color: 'from-[#00A8CC] to-[#0066FF]' },
]

export function Careers() {
  return (
    <section
      id="careers"
      className="relative bg-black px-6 pb-28 pt-8 md:px-10 md:pb-36 md:pt-10"
    >
      <div className="mx-auto max-w-xl text-center">
        <h2 className="font-sans text-xl font-bold tracking-[0.14em] text-white uppercase drop-shadow-[0_0_18px_rgba(255,255,255,0.25)] sm:text-2xl md:text-[1.75rem] md:tracking-[0.18em]">
          Careers
        </h2>

        <p className="mt-7 font-sans text-[15px] leading-relaxed font-semibold text-white drop-shadow-[0_1px_3px_rgba(0,0,0,0.8)] sm:text-base md:mt-9 md:leading-8">
          Our team is expanding rapidly. If you would like to be a part of our
          innovative team, please contact us at.
        </p>

        <div className="mt-10 flex justify-center md:mt-12">
          <a
            href="mailto:info@senscardio.com"
            className="group inline-flex w-full max-w-md items-center justify-between gap-4 rounded-full border border-white/25 bg-transparent px-6 py-3.5 transition-all duration-300 hover:border-accent-cyan/70 hover:bg-white/[0.04] hover:shadow-[0_0_28px_rgba(0,102,255,0.28)] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent-cyan/50 sm:px-7 sm:py-4"
          >
            <span className="font-sans text-sm font-medium text-white transition-colors sm:text-base">
              info@senscardio.com
            </span>
            <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-white/20 transition-all duration-300 group-hover:border-accent-cyan/60 group-hover:bg-accent/20">
              <ArrowRight
                className="h-4 w-4 text-white/80 transition-transform duration-300 group-hover:translate-x-0.5 group-hover:text-accent-cyan"
                strokeWidth={1.75}
              />
            </span>
          </a>
        </div>

        <div className="mt-12 flex flex-col items-center gap-3 md:mt-14">
          <div className="flex -space-x-2.5">
            {TEAM.map((member) => (
              <div
                key={member.name}
                className={`flex h-8 w-8 items-center justify-center rounded-full border-2 border-black bg-gradient-to-br ${member.color} text-[10px] font-semibold text-white/90`}
                title={member.name}
              >
                {member.name[0]}
              </div>
            ))}
          </div>
          <p className="font-sans text-xs font-medium text-white/60 sm:text-sm">
            Join our mission.
          </p>
        </div>
      </div>

      <Sparkle
        className="absolute right-8 bottom-10 h-4 w-4 text-white/35 md:right-16 md:bottom-16 md:h-5 md:w-5"
        strokeWidth={1.25}
        fill="currentColor"
        aria-hidden
      />
    </section>
  )
}
