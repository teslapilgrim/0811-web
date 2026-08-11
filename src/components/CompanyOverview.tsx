export function CompanyOverview() {
  return (
    <section
      id="overview"
      className="relative bg-black px-6 pb-10 pt-16 md:px-10 md:pb-14 md:pt-24"
    >
      {/* Soft blue glow bleeding from hero */}
      <div
        aria-hidden
        className="pointer-events-none absolute inset-x-0 -top-16 h-32 bg-[radial-gradient(ellipse_at_50%_0%,rgba(0,102,255,0.28),transparent_70%)]"
      />

      <div className="relative mx-auto max-w-3xl text-center">
        <h2 className="font-sans text-xl font-bold tracking-[0.14em] text-white uppercase drop-shadow-[0_0_18px_rgba(255,255,255,0.25)] sm:text-2xl md:text-[1.75rem] md:tracking-[0.18em]">
          Company Overview
        </h2>

        <p className="mt-7 font-sans text-[15px] leading-relaxed font-semibold text-white drop-shadow-[0_1px_3px_rgba(0,0,0,0.8)] sm:text-base md:mt-9 md:text-lg md:leading-8">
          Founded in 2024, SensCardio Medical is a privately held, venture-backed
          medical device company based in Boston.
        </p>

        {/* Catheter divider — matches third reference */}
        <div className="mx-auto mt-12 flex max-w-md items-center justify-center md:mt-16 md:max-w-lg">
          <img
            src="/images/catheter-device.png"
            alt=""
            className="h-auto w-full max-w-[340px] object-contain drop-shadow-[0_0_16px_rgba(0,102,255,0.35)] md:max-w-[420px]"
            aria-hidden
          />
        </div>
      </div>
    </section>
  )
}
