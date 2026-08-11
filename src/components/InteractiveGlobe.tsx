import { useEffect, useRef, useState, useCallback } from 'react'
import Globe, { type GlobeMethods } from 'react-globe.gl'
import * as THREE from 'three'

/** Bright Blue Marble — same as https://globe.gl/example/clouds/ */
const EARTH_IMAGE =
  'https://cdn.jsdelivr.net/npm/three-globe/example/img/earth-blue-marble.jpg'
const BUMP_IMAGE =
  'https://cdn.jsdelivr.net/npm/three-globe/example/img/earth-topology.png'
const CLOUDS_IMG = '/images/clouds.png'
const CLOUDS_ALT = 0.004
const CLOUDS_ROTATION_SPEED = -0.006 // deg/frame

const BOSTON = {
  lat: 42.3601,
  lng: -71.0589,
  name: 'Boston',
}

type Marker = typeof BOSTON

type Props = {
  className?: string
}

export function InteractiveGlobe({ className = '' }: Props) {
  const globeRef = useRef<GlobeMethods | undefined>(undefined)
  const containerRef = useRef<HTMLDivElement>(null)
  const [size, setSize] = useState({ width: 0, height: 0 })
  const cloudsRef = useRef<THREE.Mesh | null>(null)
  const rafRef = useRef<number>(0)

  const updateSize = useCallback(() => {
    const el = containerRef.current
    if (!el) return
    const { width, height } = el.getBoundingClientRect()
    setSize({
      width: Math.max(1, Math.floor(width)),
      height: Math.max(1, Math.floor(height)),
    })
  }, [])

  useEffect(() => {
    updateSize()
    const el = containerRef.current
    if (!el) return
    const ro = new ResizeObserver(updateSize)
    ro.observe(el)
    return () => ro.disconnect()
  }, [updateSize])

  useEffect(() => {
    const globe = globeRef.current
    if (!globe || size.width === 0) return

    // Northern Hemisphere — Americas / North Atlantic
    globe.pointOfView({ lat: 35, lng: -40, altitude: 1.85 }, 0)

    const controls = globe.controls()
    controls.enableDamping = true
    controls.dampingFactor = 0.08
    controls.enableZoom = true
    controls.zoomSpeed = 0.65
    controls.enablePan = false
    controls.autoRotate = true
    controls.autoRotateSpeed = 0.45
    controls.minPolarAngle = 0.15
    controls.maxPolarAngle = Math.PI * 0.52
    controls.minDistance = 140
    controls.maxDistance = 420

    const onStart = () => {
      controls.autoRotate = false
    }
    const onEnd = () => {
      window.setTimeout(() => {
        controls.autoRotate = true
      }, 2500)
    }
    controls.addEventListener('start', onStart)
    controls.addEventListener('end', onEnd)

    // Cloud layer (same approach as globe.gl clouds example)
    const loader = new THREE.TextureLoader()
    loader.load(CLOUDS_IMG, (cloudsTexture) => {
      // Avoid adding twice on resize / remount
      if (cloudsRef.current) {
        globe.scene().remove(cloudsRef.current)
        cloudsRef.current.geometry.dispose()
        ;(cloudsRef.current.material as THREE.Material).dispose()
        cloudsRef.current = null
      }

      const radius = globe.getGlobeRadius() * (1 + CLOUDS_ALT)
      const clouds = new THREE.Mesh(
        new THREE.SphereGeometry(radius, 75, 75),
        new THREE.MeshPhongMaterial({
          map: cloudsTexture,
          transparent: true,
          depthWrite: false,
        }),
      )
      cloudsRef.current = clouds
      globe.scene().add(clouds)

      const rotateClouds = () => {
        if (!cloudsRef.current) return
        cloudsRef.current.rotation.y +=
          (CLOUDS_ROTATION_SPEED * Math.PI) / 180
        rafRef.current = requestAnimationFrame(rotateClouds)
      }
      cancelAnimationFrame(rafRef.current)
      rafRef.current = requestAnimationFrame(rotateClouds)
    })

    return () => {
      controls.removeEventListener('start', onStart)
      controls.removeEventListener('end', onEnd)
      cancelAnimationFrame(rafRef.current)
      if (cloudsRef.current) {
        globe.scene().remove(cloudsRef.current)
        cloudsRef.current.geometry.dispose()
        ;(cloudsRef.current.material as THREE.Material).dispose()
        cloudsRef.current = null
      }
    }
  }, [size.width, size.height])

  return (
    <div
      ref={containerRef}
      className={`relative h-full w-full touch-none ${className}`}
      aria-label="Interactive 3D globe — Northern Hemisphere"
    >
      {size.width > 0 && (
        <Globe
          ref={globeRef}
          width={size.width}
          height={size.height}
          backgroundColor="rgba(0,0,0,0)"
          globeImageUrl={EARTH_IMAGE}
          bumpImageUrl={BUMP_IMAGE}
          showAtmosphere
          atmosphereColor="#6bb7ff"
          atmosphereAltitude={0.18}
          enablePointerInteraction
          animateIn={false}
          htmlElementsData={[BOSTON]}
          htmlLat={(d: object) => (d as Marker).lat}
          htmlLng={(d: object) => (d as Marker).lng}
          htmlAltitude={0.015}
          htmlElement={(d) => {
            const marker = d as Marker
            const el = document.createElement('div')
            el.style.pointerEvents = 'none'
            el.innerHTML = `
              <div style="display:flex;align-items:center;gap:6px;user-select:none;">
                <span style="
                  width:14px;height:14px;display:inline-flex;align-items:center;justify-content:center;
                  filter:drop-shadow(0 0 8px #00D2FF);
                ">
                  <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
                    <path fill="#00D2FF" d="M12 1 L14.2 9.2 L22.5 12 L14.2 14.8 L12 23 L9.8 14.8 L1.5 12 L9.8 9.2 Z"/>
                    <circle cx="12" cy="12" r="2" fill="#fff"/>
                  </svg>
                </span>
                <span style="
                  color:#fff;font:600 12px/1 Inter,system-ui,sans-serif;
                  text-shadow:0 0 6px #000,0 1px 3px #000;
                  letter-spacing:0.02em;
                ">${marker.name}</span>
              </div>
            `
            return el
          }}
        />
      )}

      <div
        aria-hidden
        className="pointer-events-none absolute inset-x-0 bottom-0 h-[10%] bg-gradient-to-t from-black/30 to-transparent"
      />
    </div>
  )
}
