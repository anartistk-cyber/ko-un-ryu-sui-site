// 画像の実寸（px）。<img> に width/height を付けて、読み込み前に場所を確保する（表示のガタつきを防ぐ）。
// 見た目の大きさは CSS が決める。ここに無い画像は何も付けない。画像を差し替えたら実寸に合わせて直す。
const DIMS: Record<string, [number, number]> = {
  "/images/company-logo_s210.jpg": [210, 197],
  "/images/training-salon_b2a51844.jpg": [1280, 960],
  "/images/flow-cloud-exterior_9a36efba.jpg": [1477, 1108],
  "/images/flow-cloud-interior_15a0524c.jpg": [1108, 1477],
  "/images/glow-salon-interior_768ab430.jpg": [1108, 1477],
  "/images/glow-reception_7c41b63c.jpg": [1108, 1477],
  "/images/team-meeting_f47f2a94.jpg": [1280, 960],
  "/images/team-event_287a856c.jpg": [1280, 720],
  "/images/representative-fujitsu-kazuhiko_e45df51f.jpg": [960, 1280],
  "/images/shampoo-booth_bce574f7.jpg": [1280, 960],
  "/images/team-salon_3c550db9.jpg": [1280, 960],
  "/images/team-dinner_f7b1140e.jpg": [1280, 960],
  "/images/staff-shion-portrait_5de9f0d1.jpg": [1081, 1513],
  "/images/staff-ayuna-portrait_38e7b974.jpg": [1081, 1513],
  "/images/staff-moe-portrait_a1.jpg": [960, 1280],
  "/images/gallery-salonwork.jpg": [1000, 750],
  "/images/gallery-exterior.jpg": [750, 1000],
  "/images/gallery-lesson-wig.jpg": [900, 1200],
  "/images/gallery-team-pose.jpg": [1000, 750],
  "/images/gallery-award.jpg": [750, 1000],
  "/images/gallery-dinner.jpg": [750, 1000],
  "/images/gallery-lesson-cut.jpg": [1200, 900],
  "/images/gallery-lesson-counsel.jpg": [1200, 900],
};

export function imgDims(src: string): { width?: number; height?: number } {
  const d = DIMS[src];
  return d ? { width: d[0], height: d[1] } : {};
}
