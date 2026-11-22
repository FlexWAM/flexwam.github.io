/** Illustrative values only: not measured losses from the paper. */
export const referenceLoss = 0.2;
type View = { id: string; label: string; color: string; maskedLoss: number };
export const cfExamples = {
  pencil: {
    title: "Pencil case packing · Pen placement",
    task: "pen placement",
    source: "the supplied teaser slide",
    insight: "The left-wrist view receives the highest weight in this example.",
    views: [
      { id: "global", label: "Global", color: "#0071e3", maskedLoss: 0.26 },
      { id: "left-wrist", label: "Left wrist", color: "#8554cf", maskedLoss: 0.52 },
      { id: "right-wrist", label: "Right wrist", color: "#198573", maskedLoss: 0.22 },
    ],
  },
  cable: {
    title: "Ethernet cable insertion · Alignment",
    task: "Ethernet connector alignment",
    source: "the supplied teaser slide",
    insight: "Side and wrist views receive higher weights during alignment in this example.",
    views: [
      { id: "cable-global", label: "Global", color: "#0071e3", maskedLoss: 0.23 },
      { id: "cable-side", label: "Side", color: "#8554cf", maskedLoss: 0.43 },
      { id: "cable-wrist", label: "Wrist", color: "#198573", maskedLoss: 0.48 },
    ],
  },
  zipping: {
    title: "Pencil case packing · Zipping in progress",
    task: "pencil-case zipper closure midway through the pull",
    source: "synchronized Wan routing video at 33.925 seconds",
    insight: "The global view receives the highest weight midway through the zipper pull in this example.",
    views: [
      { id: "zipping-global", label: "Global", color: "#0071e3", maskedLoss: 0.48 },
      { id: "zipping-left-wrist", label: "Left wrist", color: "#8554cf", maskedLoss: 0.36 },
      { id: "zipping-right-wrist", label: "Right wrist", color: "#198573", maskedLoss: 0.23 },
    ],
  },
  conveyor: {
    title: "Conveyor sorting · Block pickup",
    task: "block pickup from the conveyor",
    source: "synchronized routing video at 10 seconds",
    insight: "The right-wrist view receives the highest weight during block pickup in this example.",
    views: [
      { id: "conveyor-global", label: "Global", color: "#0071e3", maskedLoss: 0.27 },
      { id: "conveyor-left-wrist", label: "Left wrist", color: "#8554cf", maskedLoss: 0.23 },
      { id: "conveyor-right-wrist", label: "Right wrist", color: "#198573", maskedLoss: 0.51 },
    ],
  },
  round: {
    title: "Round peg-in-hole · Insertion",
    task: "round peg insertion",
    source: "synchronized routing video at 6.5 seconds",
    insight: "The wrist view receives the highest weight during round peg insertion in this example.",
    views: [
      { id: "peg-round-global", label: "Global", color: "#0071e3", maskedLoss: 0.24 },
      { id: "peg-round-side", label: "Side", color: "#8554cf", maskedLoss: 0.25 },
      { id: "peg-round-wrist", label: "Wrist", color: "#198573", maskedLoss: 0.49 },
    ],
  },
};

export function valuesFor(views: View[]) {
  const deltas = views.map((view) => view.maskedLoss - referenceLoss);
  const mean = deltas.reduce((sum, value) => sum + value, 0) / deltas.length;
  const std = Math.sqrt(deltas.reduce((sum, value) => sum + (value - mean) ** 2, 0) / deltas.length);
  const credits = deltas.map((value) => (value - mean) / (std + 1e-8));
  // Illustratively, the critic fits these credits and the router matches its
  // soft target at temperature 1. Real CF evaluations and the critic train only.
  const maximum = Math.max(...credits);
  const exp = credits.map((value) => Math.exp(value - maximum));
  const total = exp.reduce((sum, value) => sum + value, 0);
  return { deltas, credits, targets: exp.map((value) => value / total) };
}

export function stagesFor(views: View[]) {
  return [
    {
      label: "Reference",
      title: "All views. One reference.",
      description: "Set every view gate to one and evaluate the reference action loss.",
    },
    ...views.map((view) => ({
      label: `Mask ${view.label.toLowerCase()}`,
      title: `Remove the ${view.label.toLowerCase()} branch.`,
      description: "Keep the other views available. Measure the change in action loss.",
    })),
    {
      label: "Normalize",
      title: "From loss changes to view weights.",
      description: "The same bars transform from loss sensitivity into normalized view weights.",
    },
  ];
}
