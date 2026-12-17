/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Objectives, hints, and lesson links for the forty rooms.
   Goals, starts, and fixed forces stay in rooms.js. */

const coord = {
  href: "courses/01-engineering-foundations/lessons/02-coordinates.html",
  title: "Coordinates and vectors",
};
const comp = {
  href: "courses/01-engineering-foundations/lessons/03-components.html",
  title: "Vector components and trigonometry",
};
const eq = {
  href: "courses/01-engineering-foundations/lessons/04-equilibrium.html",
  title: "Vector addition and engineering equilibrium",
};
const supports = {
  href: "courses/05-statics-structural-mechanics/lessons/01-supports.html",
  title: "Supports and Boundary Conditions",
};
const freeBody = {
  href: "courses/05-statics-structural-mechanics/lessons/02-equilibrium.html",
  title: "Free-Body Diagrams and Equilibrium",
};
const bend = {
  href: "courses/05-statics-structural-mechanics/lessons/09-bending.html",
  title: "Section Properties and Bending Stress",
};
const curves = {
  href: "courses/06-computational-geometry/lessons/04-curves.html",
  title: "Parametric Curves",
};
const surfaces = {
  href: "courses/06-computational-geometry/lessons/06-surfaces.html",
  title: "Parametric Surfaces",
};
const bench = {
  href: "research/shellbench/index.html",
  title: "ShellBench dossier",
};

const HOLD = "HOLD 0.18. The leftover length must sit at or below this.";
const COUNT = "A stored ShellBench mark, inside the room grace. This room does not calculate the mark.";
const SECTION = "Teaching band on k t squared, with k = 16. Not a code check and not a finite-element analysis.";

function entry({ objective, hints, condition, tolerance, lesson, statement, equation, example }) {
  return {
    objective,
    hints,
    check: {
      condition,
      tolerance,
      lessonHref: lesson.href,
      lessonTitle: lesson.title,
      equation: equation || "",
    },
    statement,
    example: example || "",
  };
}

export const ROOM_GUIDE = {
  push: entry({
    objective: "Send one force through the ring.",
    hints: [
      "The ring sits to the right of the start. Point your arrow that way.",
      "A longer arrow is a harder push. The point has to reach the ring in the time the room allows.",
      "Keep the arrow nearly level. A large up or down part carries the point off the ring.",
    ],
    condition: "The point's path enters the ring.",
    tolerance: "Ring radius 0.62 over 2.2 seconds.",
    lesson: coord,
    statement: "A force is a push or a pull. The point moves along the arrow you set.",
    equation: "The motion follows the force. Reach means the path enters the ring.",
    example: "An arrow along positive x, longer than a short nudge, points at the ring. The picture then flies the point. Try is the check.",
  }),
  still: entry({
    objective: "Leave the point with no push.",
    hints: [
      "Any arrow that still has length is still a push.",
      "Shrink the arrow until the magnitude readout is near zero.",
      "This room has no other force. The leftover is your arrow alone.",
    ],
    condition: "The only force is yours, and the leftover length is within HOLD.",
    tolerance: HOLD,
    lesson: eq,
    statement: "With no force, the point stays. Sum of forces equals zero because the only force is gone.",
    equation: "Sum of forces = 0. Here that sum is your arrow.",
    example: "The arrow [0, 0, 0] has magnitude 0. The residual is 0, which is inside HOLD 0.18.",
  }),
  match: entry({
    objective: "Cancel the grey arrow with yours.",
    hints: [
      "The grey arrow points one way. Yours needs to point the other way.",
      "Match its length. Cancelling is not the same as deleting the grey arrow.",
      "Watch the residual. It falls when the two arrows oppose each other.",
    ],
    condition: "Your force plus the fixed force has leftover length within HOLD.",
    tolerance: HOLD,
    lesson: eq,
    statement: "Two equal forces in opposite directions cancel. Both forces are still there.",
    equation: "F_yours + F_fixed = 0.",
    example: "The fixed force is [1, 0, 0]. The student force [-1, 0, 0] leaves a residual of [0, 0, 0].",
  }),
  slant: entry({
    objective: "Cancel a force that is not level.",
    hints: [
      "Face the grey arrow. Level is not required.",
      "The cancelling arrow has the same length, the opposite way.",
      "Use the residual components. Each one should fall, not only the horizontal part.",
    ],
    condition: "Your force opposes the slanted fixed force, inside HOLD.",
    tolerance: HOLD,
    lesson: comp,
    statement: "Cancelling still means the same length in the opposite direction, on a slant as on a level line.",
    equation: "F_yours = -F_fixed, component by component.",
    example: "The fixed force is [0.6, 0.8, 0.35]. The opposite arrow is [-0.6, -0.8, -0.35].",
  }),
  two: entry({
    objective: "Cancel two forces with one arrow.",
    hints: [
      "The picture does not draw the sum. You have to answer both grey arrows.",
      "One component answers the sideways force. Another answers the upward force.",
      "After a miss, the sand arrow is the sum that is still left.",
    ],
    condition: "Your one force cancels the sum of the fixed forces, inside HOLD.",
    tolerance: HOLD,
    lesson: eq,
    statement: "Two forces add to one sum. One arrow can cancel that sum.",
    equation: "F_yours + F_1 + F_2 = 0.",
    example: "The fixed forces are [1, 0, 0] and [0, 1, 0]. Their sum is [1, 1, 0]. The opposite arrow is [-1, -1, 0].",
  }),
  weight: entry({
    objective: "Hold a downward force with an upward one.",
    hints: [
      "The grey arrow points down. Yours needs to point up.",
      "Make the lengths match. A sideways part does not hold the weight.",
      "The residual y component is the part still unbalanced.",
    ],
    condition: "An upward force balances the downward fixed force, inside HOLD.",
    tolerance: HOLD,
    lesson: eq,
    statement: "Weight is a force straight down. An equal force straight up holds the point.",
    equation: "F_up + W = 0.",
    example: "The fixed force is [0, -1, 0]. The holding force is [0, 1, 0].",
  }),
  shove: entry({
    objective: "Answer a weight and a sideways push together.",
    hints: [
      "Straight up answers only the weight. The sideways push would remain.",
      "The holding arrow leans. It has an upward part and a part against the shove.",
      "Read both residual components. Both have to fall.",
    ],
    condition: "One force cancels the weight and the sideways push, inside HOLD.",
    tolerance: HOLD,
    lesson: comp,
    statement: "One holding force can answer a weight and a sideways push. It is not straight up.",
    equation: "F_yours + W + F_side = 0.",
    example: "The fixed forces are [0, -1, 0] and [0.85, 0, 0]. The opposite arrow is [-0.85, 1, 0].",
  }),
  joint: entry({
    objective: "Hold a point where three forces meet.",
    hints: [
      "Add the grey arrows in your head, or watch the residual after a try.",
      "Your one arrow faces the opposite of that sum.",
      "A component that is still large is the direction you have not answered.",
    ],
    condition: "One force cancels the sum of the three fixed forces, inside HOLD.",
    tolerance: HOLD,
    lesson: eq,
    statement: "A joint is a point where forces meet. One force holds it when that force cancels their sum.",
    equation: "F_yours + F_1 + F_2 + F_3 = 0.",
    example: "The three fixed forces sum to [0.45, -0.70, 0.30]. The opposite arrow is [-0.45, 0.70, -0.30].",
  }),
  rope: entry({
    objective: "Pull along the rope until the point stays.",
    hints: [
      "A rope only pulls along itself, toward the far end.",
      "A push the other way is not a pull. The rope will not carry it.",
      "Line the handle up with the rope, then match the length that cancels the grey arrow.",
    ],
    condition: "The tension along the rope cancels the fixed force, inside HOLD.",
    tolerance: HOLD,
    lesson: supports,
    statement: "A rope carries tension along its length. That pull can cancel a force aimed the other way.",
    equation: "The force in the rope is the part of your arrow along the rope, and only the pull.",
  }),
  slack: entry({
    objective: "Leave a rope slack when the push is the wrong way.",
    hints: [
      "A rope that is pushed goes slack and carries nothing.",
      "Pulling would be the wrong way for this grey force.",
      "Push along the rope, past the band. A zero arrow is idle, and a pull is tension.",
    ],
    condition: "Push along the rope, past HOLD. A zero arrow is idle. A pull is tension.",
    tolerance: HOLD,
    lesson: supports,
    statement: "A slack rope carries no force. Pushing a rope does not make compression.",
    equation: "Tension is zero when the rope is not pulled.",
  }),
  stick: entry({
    objective: "Push back along the stick.",
    hints: [
      "A stick can push along its length. That push is compression.",
      "This is the force the rope could not answer.",
      "Stay on the stick's line. Across the stick does not count.",
    ],
    condition: "Compression along the stick cancels the fixed force, inside HOLD.",
    tolerance: HOLD,
    lesson: supports,
    statement: "A stick can carry compression along its length.",
    equation: "The stick force is the part of your arrow along the stick, including a push.",
  }),
  tie: entry({
    objective: "Pull with the stick, along its length.",
    hints: [
      "A stick can pull as well as push. The pull is still along the stick.",
      "The grey force points away from the far end. Pull toward it.",
      "Across the stick is not tension.",
    ],
    condition: "Tension along the stick cancels the fixed force, inside HOLD.",
    tolerance: HOLD,
    lesson: freeBody,
    statement: "When a stick pulls, it is in tension, and the force still runs along the stick.",
    equation: "Tension is the pull along the member axis.",
  }),
  across: entry({
    objective: "Turn the stick onto the push.",
    hints: [
      "A stick does not carry a force across itself.",
      "Turn it until it lines up with the grey push.",
      "If the residual barely changes, the stick is still across the force.",
    ],
    condition: "The stick axis lines up with the force it must carry, inside HOLD.",
    tolerance: HOLD,
    lesson: freeBody,
    statement: "A stick carries force along its length, not across itself.",
    equation: "Only the component along the member axis is carried.",
  }),
  floor: entry({
    objective: "Match the weight with an upward push from the ground.",
    hints: [
      "The ground pushes straight out of the surface. Here that is up.",
      "The ground does not pull.",
      "Match the downward length. A sideways part is not the ground's push.",
    ],
    condition: "The upward support balances the weight, inside HOLD.",
    tolerance: HOLD,
    lesson: supports,
    statement: "The ground pushes back on what stands on it. It does not pull.",
    equation: "The support force is normal to the surface, against the weight.",
  }),
  roller: entry({
    objective: "Let the roller push on its normal only.",
    hints: [
      "A roller pushes square to the surface. It does not hold a sideways force.",
      "Aim along that normal.",
      "If a sideways residual remains, the roller was never going to carry it.",
    ],
    condition: "The roller force along its normal balances the part it can carry, inside HOLD.",
    tolerance: HOLD,
    lesson: supports,
    statement: "A roller provides a force along its normal and does not resist sliding along the surface.",
    equation: "The roller force is the outward normal component only.",
  }),
  pin: entry({
    objective: "Let the pin answer the force in its plane.",
    hints: [
      "A pin can push or pull in the plane. It is not limited to one line.",
      "Answer both components of the grey force.",
      "The residual shows the component you have not matched.",
    ],
    condition: "The pin force cancels the fixed force in the plane, inside HOLD.",
    tolerance: HOLD,
    lesson: supports,
    statement: "A pin can carry a force in more than one direction in its plane.",
    equation: "The pin reaction balances the sum of the other forces at the joint.",
  }),
  sag: entry({
    objective: "Lower the point until the ropes carry the weight.",
    hints: [
      "Each rope pulls along itself. The upward parts have to add up to the weight.",
      "A deeper sag makes each pull smaller. Too shallow and the pull hits the limit.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The two rope forces balance the weight without passing the force limit.",
    tolerance: "Force limit on each rope, then leftover within the form check.",
    lesson: curves,
    statement: "Two sloping ropes hold a weight. A deeper sag needs a smaller pull in each rope. This is the start of a shape, not ShellForm.",
  }),
  kink: entry({
    objective: "Place the second weight so both stay on the rope.",
    hints: [
      "The rope bends at each weight.",
      "The steeper parts carry weight. The flatter middle carries the sideways pull.",
      "Slide along the rope. This is a shape, not ShellForm.",
    ],
    condition: "Both weights stay when the rope forces balance, inside the form check.",
    tolerance: "Form equilibrium of the rope joints.",
    lesson: curves,
    statement: "A rope kinks at each weight. The sideways pull is shared along the rope. This is the start of a shape, not ShellForm.",
  }),
  arch: entry({
    objective: "Turn the curve over so it stands as an arch.",
    hints: [
      "An arch pushes. It is the cable turned over.",
      "The shape still has to meet the load.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The arch members balance the load in compression along themselves.",
    tolerance: "Form equilibrium. Not a shell analysis.",
    lesson: curves,
    statement: "Turn a cable over and the same shape pushes as an arch. This is the start of a shape, not ShellForm.",
  }),
  thrust: entry({
    objective: "Give the arch feet a place to push.",
    hints: [
      "The arch pushes outward at its feet.",
      "Something has to answer that thrust.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The feet can take the thrust and the arch stays in equilibrium.",
    tolerance: "Form equilibrium at the feet.",
    lesson: freeBody,
    statement: "An arch needs its feet to take the outward thrust. This is the start of a shape, not ShellForm.",
  }),
  bound: entry({
    objective: "Tie the feet so the thrust has a path.",
    hints: [
      "A tie between the feet can hold the outward thrust.",
      "The tie pulls. It does not replace the arch.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The tie balances the horizontal thrust.",
    tolerance: "Form equilibrium of the tied arch.",
    lesson: freeBody,
    statement: "A tie can hold the feet of an arch against the thrust. This is the start of a shape, not ShellForm.",
  }),
  crossing: entry({
    objective: "Cross two arches so they share the load.",
    hints: [
      "Each arch still carries force along itself.",
      "The crossing is where those forces meet.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The crossing joint balances.",
    tolerance: "Form equilibrium at the crossing.",
    lesson: surfaces,
    statement: "Crossed arches meet at a joint. This is the start of a shape, not ShellForm.",
  }),
  vault: entry({
    objective: "Turn the arch up into the start of a vault.",
    hints: [
      "A vault is the arch idea carried into a surface.",
      "The load still has to run to the supports.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The vault shape sends the load to the supports.",
    tolerance: "Form equilibrium. Not ShellForm.",
    lesson: surfaces,
    statement: "A vault starts from the arch turned into a surface. This is the start of a shape, not ShellForm.",
  }),
  edge: entry({
    objective: "See what the edge of the shape must carry.",
    hints: [
      "The edge is where the surface meets its support.",
      "A force that misses the edge is still looking for a path.",
      "This is the start of a shape, not ShellForm.",
    ],
    condition: "The edge force balances the share of the load that arrives there.",
    tolerance: "Form equilibrium at the edge.",
    lesson: surfaces,
    statement: "The edge of a shape has to carry what the surface sends it. This is the start of a shape, not ShellForm.",
  }),
  depth: entry({
    objective: "Give a flat span enough depth.",
    hints: [
      "A flat span bends. Depth is what resists that bend.",
      "Twice the depth carries four times the bend, for this rectangular rib.",
      "The check is k t squared, with k = 16. It is not a code check.",
    ],
    condition: "The teaching capacity k t squared covers the moment.",
    tolerance: SECTION,
    lesson: bend,
    statement: "A flat span needs depth. The teaching check is k t squared, with k = 16. It is not a code check.",
  }),
  middle: entry({
    objective: "Put the depth where the bend is largest.",
    hints: [
      "On a span sitting on both ends, the bend is largest in the middle.",
      "Depth near an end leaves the middle thin.",
      "This is the teaching section check, not a code check.",
    ],
    condition: "The thicker patch covers the largest moment.",
    tolerance: SECTION,
    lesson: bend,
    statement: "Depth belongs where the bend is largest. The teaching check is k t squared. It is not a code check.",
  }),
  root: entry({
    objective: "Put depth at the root of a cantilever.",
    hints: [
      "A cantilever's bend is largest at the root, not at the tip.",
      "Depth at the tip leaves the root to fold.",
      "Teaching check only. Not a code check.",
    ],
    condition: "The thick patch sits on the root moment.",
    tolerance: SECTION,
    lesson: bend,
    statement: "On a cantilever the depth belongs at the root. Teaching check k t squared, not a code check.",
  }),
  plumb: entry({
    objective: "Stand the pier on the line of the weight.",
    hints: [
      "A pier works when the weight runs down its axis.",
      "Move it until that line is plumb.",
      "Teaching check only. Not a code check.",
    ],
    condition: "The weight's line falls inside the pier.",
    tolerance: SECTION,
    lesson: bend,
    statement: "The pier stands when the weight is on its line. Teaching check, not a code check.",
  }),
  dent: entry({
    objective: "See where a dent loses the section.",
    hints: [
      "A dent removes depth where the bend may need it.",
      "Compare the capacity with the moment at that place.",
      "Teaching check k t squared. Not a code check.",
    ],
    condition: "The remaining depth still covers the moment, or the room shows that it does not.",
    tolerance: SECTION,
    lesson: bend,
    statement: "A dent cuts the depth that resists bending. Teaching check k t squared, not a code check.",
  }),
  spare: entry({
    objective: "See where extra depth is spare.",
    hints: [
      "Extra depth away from the bend does little.",
      "Put what you have on the peak moment.",
      "Teaching check only.",
    ],
    condition: "The spare thickness is not required once the peak is covered.",
    tolerance: SECTION,
    lesson: bend,
    statement: "Depth away from the bend can be spare. Teaching check k t squared, not a code check.",
  }),
  rib: entry({
    objective: "Let a rib carry the bend with little extra material.",
    hints: [
      "A rib gathers depth on a line.",
      "The rest of the span can stay thin if the rib is in the right place.",
      "Teaching check only. Not a code check.",
    ],
    condition: "The rib's teaching capacity covers the moment.",
    tolerance: SECTION,
    lesson: bend,
    statement: "A rib puts depth on a line. Teaching check k t squared, not a code check.",
  }),
  pile: entry({
    objective: "Read a pile of material against the shape.",
    hints: [
      "More material is not the same as a better shape.",
      "Compare the pile with what the span needs.",
      "Teaching picture only. Not a life-cycle count.",
    ],
    condition: "The pile meets the teaching depth where the room asks for it.",
    tolerance: SECTION,
    lesson: bend,
    statement: "A pile of depth is not a shape. Teaching check, not a life-cycle count and not a code check.",
  }),
  cut: entry({
    objective: "Set the shell pile on the floor median tick.",
    hints: [
      "This room reads a stored result. It does not calculate one.",
      "The grey pile is the slab. The other pile is the shell.",
      "The tick you want is the median floor cut, not a match of the two piles.",
    ],
    condition: "The shell pile sits on the stored floor median.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The median shell floor in the stored ShellBench base case sits below the slab. This room does not calculate that mark.",
  }),
  whole: entry({
    objective: "Read the whole-building median, not only the floor.",
    hints: [
      "The floor cut and the building cut are different ticks.",
      "This room does not calculate the carbon.",
      "Choose the tick the prompt names.",
    ],
    condition: "The pile sits on the stored whole-building mark.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The whole-building median is a stored ShellBench mark. This room does not calculate it.",
  }),
  pair: entry({
    objective: "Keep the two piles distinct.",
    hints: [
      "One pile is the slab and one is the shell.",
      "Matching them is not the median.",
      "The room does not calculate the difference.",
    ],
    condition: "The handle sits on the stored comparison the prompt names.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The pair of piles is a reading of a stored comparison. It is not a new calculation.",
  }),
  rose: entry({
    objective: "Notice the one building that rose.",
    hints: [
      "Most buildings in the stored set got lighter. One did not.",
      "Do not treat that one as the median.",
      "The room does not calculate the rise.",
    ],
    condition: "The reading matches the stored case the prompt names.",
    tolerance: COUNT,
    lesson: bench,
    statement: "One stored case rose. The median is a different mark. This room does not calculate either.",
  }),
  far: entry({
    objective: "Tell the far cut from the median.",
    hints: [
      "The far cut is not the result to quote.",
      "The median tick is the one the prompt names.",
      "The room does not calculate the cut.",
    ],
    condition: "The pile is on the stored tick, not the far cut.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The far cut is a stored bound, not the median. This room does not calculate it.",
  }),
  flat: entry({
    objective: "Set the line on the stored flat comparison.",
    hints: [
      "A line that rises or falls off the posts misses the mark.",
      "The posts are the stored reading.",
      "The room does not calculate a new inventory.",
    ],
    condition: "The line meets the stored flat mark.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The flat reading quotes a stored comparison. It does not calculate a building.",
  }),
  bare: entry({
    objective: "Read the count with the extra material taken off.",
    hints: [
      "Bare means the topping is not part of the quoted pile.",
      "The tick is still a stored mark.",
      "The room does not calculate the saving.",
    ],
    condition: "The pile matches the stored bare reading.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The bare reading is a stored ShellBench mark. This room does not calculate it.",
  }),
  held: entry({
    objective: "Quote the median, and keep the limit in view.",
    hints: [
      "Three ticks are drawn. The one to quote is the median.",
      "The count is A1-A3 material, not a life-cycle total.",
      "The room does not calculate the 5.66 percent median.",
    ],
    condition: "The pile sits on the upper tick, the stored median.",
    tolerance: COUNT,
    lesson: bench,
    statement: "The quoted result is the stored median. It is not a life-cycle total, and this room does not calculate it.",
  }),
};
