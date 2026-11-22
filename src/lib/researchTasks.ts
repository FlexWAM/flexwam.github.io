export const researchTasks = [
  {
    id: "cable",
    label: "Cable insertion",
    platform: "Flexiv",
    traits: ["High precision", "Tight pose tolerances"],
    trials: "20 trials",
    scene: 16,
    description:
      "Insert an Ethernet connector under tight positional and angular tolerances.",
  },
  {
    id: "peg-l",
    label: "L-shaped Peg-in-Hole",
    traits: ["High precision", "Orientation alignment"],
    platform: "Flexiv",
    trials: "20 trials",
    scene: 19,
    description:
      "Align the position and orientation of an L-shaped peg with a matching hole at 0.02 mm clearance.",
  },
  {
    id: "peg-round",
    label: "Round Peg-in-Hole",
    traits: ["High precision", "Tight clearance"],
    platform: "Flexiv",
    trials: "20 trials",
    scene: 14,
    description:
      "Insert a round peg into its matching hole at 0.02 mm clearance, where small alignment errors prevent insertion.",
  },
  {
    id: "pencil",
    label: "Pencil case packing",
    traits: ["Deformable objects", "Bimanual manipulation"],
    platform: "PiPER",
    trials: "20 trials",
    scene: 17,
    description:
      "Coordinate two arms to place the pens inside a deformable pencil case and close the zipper.",
  },
  {
    id: "conveyor",
    label: "Conveyor sorting",
    traits: ["Dynamic manipulation", "Moving targets"],
    platform: "PiPER",
    trials: "100 blocks",
    scene: 8,
    description:
      "Track, grasp, and sort moving blocks on a conveyor using complementary global and wrist views.",
  },
];
