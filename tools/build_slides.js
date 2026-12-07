const pptxgen = require('pptxgenjs');
const React = require('react');
const RDS = require('react-dom/server');
const sharp = require('sharp');
const fa = require('react-icons/fa');

const BG = 'FAFAFA', DARK = '15171E', INK = '1A1A1A', MUTED = '5F6368', CARD = 'FFFFFF';
const PN = '2B6CB0', PM = 'D97706', EOB = '7C3AED', NR = '1A1A1A', BH = '059669', LAV = 'C4B5FD';
const HF = 'Georgia', BF = 'Arial', MF = 'Times New Roman';
// "G_{μν} = x^{2}" -> runs with real sub/superscripts
function math(str, size, color = INK, extra = {}) {
  const runs = []; const re = /([_^])\{([^}]*)\}/g; let last = 0, m;
  const push = (text, o) => { if (text) runs.push({ text, options: Object.assign({ fontFace: MF, fontSize: size, color }, extra, o) }); };
  while ((m = re.exec(str))) { push(str.slice(last, m.index), {}); push(m[2], m[1] === '_' ? { subscript: true } : { superscript: true }); last = re.lastIndex; }
  push(str.slice(last), {});
  return runs;
}

async function icon(Comp, color, px = 256) {
  const svg = RDS.renderToStaticMarkup(React.createElement(Comp, { color: '#' + color, size: px }));
  const buf = await sharp(Buffer.from(svg)).resize(px, px).png().toBuffer();
  return 'image/png;base64,' + buf.toString('base64');
}

(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_16x9';
  pres.title = 'NMK Journal Club: Introductory Meeting';
  const shadow = () => ({ type: 'outer', color: '000000', opacity: 0.08, blur: 8, offset: 2, angle: 90 });

  const light = () => { const s = pres.addSlide(); s.background = { color: BG }; return s; };
  const title = (s, t, sub) => {
    s.addText(t, { x: 0.6, y: 0.35, w: 8.8, h: 0.75, fontFace: HF, fontSize: 26, bold: true, color: INK, isTextBox: true, margin: 0, valign: 'middle' });
    if (sub) s.addText(sub, { x: 0.6, y: 1.05, w: 8.8, h: 0.35, fontFace: BF, fontSize: 14, color: MUTED, isTextBox: true, margin: 0 });
  };
  const card = (s, x, y, w, h, fill = CARD) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: { color: 'E5E7EB', width: 0.75 }, shadow: shadow() });
  const iconCircle = async (s, Comp, x, y, d, color) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color }, line: { color } });
    const p = d * 0.22;
    s.addImage({ data: await icon(Comp, 'FFFFFF'), x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p });
  };
  const divider = (part, t, sub) => {
    const s = pres.addSlide(); s.background = { color: DARK };
    s.addImage({ path: 'deco_chirp.png', x: 0, y: 3.75, w: 10, h: 1.6, transparency: 55 });
    s.addText(part, { x: 0.6, y: 1.35, w: 8.8, h: 0.4, fontFace: BF, fontSize: 14, bold: true, color: LAV, charSpacing: 3, isTextBox: true, margin: 0 });
    s.addText(t, { x: 0.6, y: 1.8, w: 8.8, h: 0.9, fontFace: HF, fontSize: 36, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
    if (sub) s.addText(sub, { x: 0.6, y: 2.7, w: 8.8, h: 0.5, fontFace: BF, fontSize: 16, color: 'B8BCC6', isTextBox: true, margin: 0 });
    return s;
  };
  const figSlide = (t, img, notes) => {
    const s = light(); title(s, t);
    s.addImage({ path: img, x: 0.5, y: 1.2, w: 9, h: 3.9 });
    if (notes) s.addNotes(notes);
  };

  // 1. Title
  let s = pres.addSlide(); s.background = { color: DARK };
  s.addImage({ path: 'deco_chirp.png', x: 0, y: 3.55, w: 10, h: 1.6 });
  s.addText('NMK THEORETICAL PHYSICS JOURNAL CLUB', { x: 0.6, y: 0.9, w: 8.8, h: 0.4, fontFace: BF, fontSize: 13, bold: true, color: LAV, charSpacing: 3, isTextBox: true, margin: 0 });
  s.addText('Listening to gravity', { x: 0.6, y: 1.35, w: 8.8, h: 0.9, fontFace: HF, fontSize: 44, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
  s.addText('Gravitational waves, approximation methods and modified gravity', { x: 0.6, y: 2.25, w: 8.8, h: 0.45, fontFace: BF, fontSize: 18, color: 'D1D5DB', isTextBox: true, margin: 0 });
  s.addText('Introductory meeting  ·  Ece Alkan, University of Cambridge', { x: 0.6, y: 2.85, w: 8.8, h: 0.35, fontFace: BF, fontSize: 13, color: '9CA3AF', isTextBox: true, margin: 0 });

  // 2. Agenda: numbered steps
  s = light(); title(s, 'Plan for today');
  const agenda = [['Introductions', 'who is here'], ['Gravitational waves', 'what we detect'], ['Approximations', 'PN, PM, NR, EOB'], ['Beyond Einstein', 'scalar-tensor gravity'], ['The road ahead', 'how the club works']];
  const cols = [MUTED, PN, EOB, PM, BH];
  agenda.forEach(([a, b], i) => {
    const x = 0.6 + i * 1.78;
    if (i < agenda.length - 1) s.addShape(pres.shapes.LINE, { x: x + 0.75, y: 2.25, w: 1.78 - 0.1, h: 0, line: { color: 'D1D5DB', width: 1.5 } });
    s.addShape(pres.shapes.OVAL, { x: x + 0.15, y: 1.8, w: 0.9, h: 0.9, fill: { color: cols[i] }, line: { color: cols[i] } });
    s.addText(String(i + 1), { x: x + 0.15, y: 1.8, w: 0.9, h: 0.9, align: 'center', valign: 'middle', fontFace: HF, fontSize: 26, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
    s.addText(a, { x: x - 0.1, y: 2.95, w: 1.6, h: 0.65, align: 'center', valign: 'top', fontFace: BF, fontSize: 15, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(b, { x: x - 0.1, y: 3.6, w: 1.6, h: 0.5, align: 'center', valign: 'top', fontFace: BF, fontSize: 12, color: MUTED, isTextBox: true, margin: 0 });
  });

  // 3. Introductions: icon cards
  s = light(); title(s, 'Introductions', 'One minute each, round the room');
  const intro = [[fa.FaUser, 'Your name', 'and where you are based'], [fa.FaGraduationCap, 'Your stage', "undergrad, master's, PhD, other"], [fa.FaCompass, 'Why you are here', 'what you hope to get from the club']];
  for (let i = 0; i < 3; i++) {
    const x = 0.6 + i * 3.0;
    card(s, x, 1.75, 2.75, 2.9);
    await iconCircle(s, intro[i][0], x + 0.95, 2.05, 0.85, [PN, EOB, PM][i]);
    s.addText(intro[i][1], { x: x + 0.15, y: 3.1, w: 2.45, h: 0.45, align: 'center', fontFace: BF, fontSize: 17, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(intro[i][2], { x: x + 0.2, y: 3.55, w: 2.35, h: 0.8, align: 'center', valign: 'top', fontFace: BF, fontSize: 13, color: MUTED, isTextBox: true, margin: 0 });
  }
  s.addNotes('Note who might need catch-up material.');

  // 4. Divider
  divider('PART 1', 'Gravitational waves', 'Ripples in spacetime, and what we can hear');

  // 5. Gravity as geometry: equations left, polarisations right
  s = light(); title(s, 'Gravity is geometry, and it has waves');
  card(s, 0.6, 1.4, 4.1, 3.7);
  const eq = (t, y, size = 20, color = INK) => s.addText(math(t, size, color), { x: 0.85, y, w: 3.7, h: 0.5, isTextBox: true, margin: 0, valign: 'middle' });
  s.addText('EINSTEIN', { x: 0.85, y: 1.6, w: 3.6, h: 0.3, fontFace: BF, fontSize: 11, bold: true, color: MUTED, charSpacing: 2, isTextBox: true, margin: 0 });
  eq('G_{μν} = (8πG / c^{4}) T_{μν}', 1.9);
  s.addText('curvature  =  matter and energy', { x: 0.85, y: 2.4, w: 3.6, h: 0.3, fontFace: BF, fontSize: 12, italic: true, color: MUTED, isTextBox: true, margin: 0 });
  s.addText('WEAK FIELD', { x: 0.85, y: 2.95, w: 3.6, h: 0.3, fontFace: BF, fontSize: 11, bold: true, color: MUTED, charSpacing: 2, isTextBox: true, margin: 0 });
  eq('g_{μν} = η_{μν} + h_{μν} ,   |h| ≪ 1', 3.25, 18);
  eq('□ h̄_{μν} = −(16πG / c^{4}) T_{μν}', 3.75, 18);
  s.addText('a wave equation: gravity has waves moving at c', { x: 0.85, y: 4.3, w: 3.7, h: 0.5, fontFace: BF, fontSize: 12, italic: true, color: MUTED, isTextBox: true, margin: 0, valign: 'top' });
  s.addImage({ path: 'fig_pol2.png', x: 4.95, y: 1.75, w: 4.5, h: 4.5 * 2.5 / 5.6 });
  s.addText('Two polarisations stretch and squeeze a ring of free particles', { x: 4.95, y: 3.95, w: 4.5, h: 0.6, fontFace: BF, fontSize: 12, color: MUTED, isTextBox: true, margin: 0, valign: 'top' });
  s.addNotes('Rubber-sheet picture first if the room needs it. Only the transverse-traceless part of h radiates.');

  // 6. Big number
  s = light();
  s.addText('10⁻²¹', { x: 0.6, y: 0.9, w: 5.2, h: 2.0, fontFace: HF, fontSize: 110, bold: true, color: EOB, isTextBox: true, margin: 0 });
  s.addText('peak strain of GW150914, the first detection (14 September 2015)', { x: 0.6, y: 2.9, w: 5.0, h: 0.7, fontFace: BF, fontSize: 16, color: INK, isTextBox: true, margin: 0, valign: 'top' });
  card(s, 6.1, 1.0, 3.3, 3.6);
  await iconCircle(s, fa.FaRulerHorizontal, 6.35, 1.25, 0.7, PN);
  s.addText('LIGO arms are 4 km long', { x: 6.35, y: 2.1, w: 2.9, h: 0.4, fontFace: BF, fontSize: 15, bold: true, color: INK, isTextBox: true, margin: 0 });
  s.addText('They changed length by about 1/400 of a proton\'s width.', { x: 6.35, y: 2.5, w: 2.85, h: 1.0, fontFace: BF, fontSize: 14, color: MUTED, isTextBox: true, margin: 0, valign: 'top' });
  s.addText('Now detected routinely by LIGO, Virgo and KAGRA.', { x: 6.35, y: 3.55, w: 2.85, h: 0.8, fontFace: BF, fontSize: 14, color: MUTED, isTextBox: true, margin: 0, valign: 'top' });
  s.addNotes('Play the GW150914 chirp audio here.');

  // 7. Compact binaries: three phase cards + equation strip
  s = light(); title(s, 'Every signal has three phases', 'Two black holes or neutron stars spiral together');
  const phases = [['Inspiral', PN, 'Long and slow. Orbits shrink as energy is radiated; frequency and amplitude rise.'], ['Merger', NR, 'Strong gravity, speeds near c. Only numerical simulations capture it.'], ['Ringdown', BH, 'The remnant black hole settles, ringing at its quasinormal frequencies.']];
  phases.forEach(([n, c, d], i) => {
    const x = 0.6 + i * 3.0;
    card(s, x, 1.6, 2.75, 1.95);
    s.addText(n, { x: x + 0.2, y: 1.75, w: 2.4, h: 0.45, fontFace: HF, fontSize: 20, bold: true, color: c, isTextBox: true, margin: 0 });
    s.addText(d, { x: x + 0.2, y: 2.2, w: 2.4, h: 1.25, fontFace: BF, fontSize: 13, color: INK, isTextBox: true, margin: 0, valign: 'top' });
  });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 3.8, w: 8.75, h: 1.25, rectRadius: 0.08, fill: { color: 'EEEAFB' }, line: { color: 'EEEAFB' } });
  const lab = (t) => ({ text: t, options: { bold: true, fontFace: BF, fontSize: 12, color: EOB } });
  s.addText([lab('Quadrupole formula     '), ...math('h ~ (2G / c^{4}r) d^{2}Q/dt^{2}', 17)], { x: 0.85, y: 3.9, w: 8.3, h: 0.5, valign: 'middle', isTextBox: true, margin: 0 });
  s.addText([lab('Chirp mass     '), ...math('M_{c} = (m_{1}m_{2})^{3/5} / (m_{1}+m_{2})^{1/5}  ,    df/dt ∝ M_{c}^{5/3} f^{11/3}', 17)], { x: 0.85, y: 4.45, w: 8.3, h: 0.5, valign: 'middle', isTextBox: true, margin: 0 });
  s.addNotes('Only a changing quadrupole radiates in GR: mass conservation kills monopole radiation, momentum conservation kills dipole radiation. Remember this for scalar-tensor later. The chirp rate measures one mass combination.');

  // 8. Divider
  divider('PART 2', 'How we calculate the signal', 'No exact solution exists, so we approximate');

  figSlide('Each tool covers part of the signal', 'fig1_waveform_approximations.png', 'PN for the long inspiral, NR for the last orbits and merger, BH perturbation theory for the ringdown, EOB across all of it. NR is too expensive to run for the whole signal.');
  figSlide('Near merger, PN fails and NR takes over', 'fig2_pn_vs_nr_merger.png', 'Agreement early; PN drifts out of phase as v/c grows. EOB, calibrated to NR, follows the true signal.');
  figSlide('Which approximation applies where', 'fig3_regime_map.png', 'Bound orbits sit on v^2 ~ GM/r, so slow and weak go together: PN. PM keeps all powers of v: fly-bys. NR: strong field.');
  figSlide('Post-Newtonian: powers of v²/c²', 'fig4_post_newtonian.png', 'Precession at 1PN, spin-orbit and tails at 1.5PN, radiation reaction at 2.5PN. Scalar-tensor dipole radiation at -1PN in the flux.');
  figSlide('Post-Minkowskian: powers of G, any speed', 'fig5_post_minkowskian.png', 'Deflection angle order by order in G; each order resums all velocity corrections.');
  figSlide('PN and PM: same terms, different slices', 'fig6_pn_pm_grid.png', 'PM takes a row, PN a diagonal. Overlaps are cross-checks.');
  figSlide('EOB: two bodies mapped to one', 'fig7_effective_one_body.png', 'Reduced-mass particle in a deformed BH spacetime; PN, PM, NR and ringdown information feed in.');

  // 16. Divider
  divider('PART 3', 'Beyond Einstein', 'Using gravitational waves to test general relativity');

  // 17. Why question Einstein: three icon cards + callout
  s = light(); title(s, 'GR works, but three puzzles remain');
  const puzz = [[fa.FaExpandArrowsAlt, 'Dark energy', 'What drives the accelerating expansion?'], [fa.FaEyeSlash, 'Dark matter', 'Most of the mass we infer, we cannot see'], [fa.FaAtom, 'Quantum gravity', 'GR and quantum theory do not fit together']];
  for (let i = 0; i < 3; i++) {
    const x = 0.6 + i * 3.0;
    card(s, x, 1.45, 2.75, 2.15);
    await iconCircle(s, puzz[i][0], x + 0.2, 1.65, 0.65, MUTED);
    s.addText(puzz[i][1], { x: x + 0.2, y: 2.4, w: 2.4, h: 0.4, fontFace: BF, fontSize: 16, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(puzz[i][2], { x: x + 0.2, y: 2.8, w: 2.4, h: 0.7, fontFace: BF, fontSize: 13, color: MUTED, isTextBox: true, margin: 0, valign: 'top' });
  }
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 3.9, w: 8.75, h: 1.1, rectRadius: 0.08, fill: { color: DARK }, line: { color: DARK } });
  s.addText([
    { text: 'Gravitational waves probe gravity where it is strongest and fastest. ', options: { bold: true, color: 'FFFFFF' } },
    { text: 'Before 2015, every test was in weak fields.', options: { color: 'B8BCC6' } },
  ], { x: 0.85, y: 3.9, w: 8.3, h: 1.1, valign: 'middle', fontFace: BF, fontSize: 15, isTextBox: true, margin: 0 });

  // 18. Scalar-tensor
  s = light(); title(s, 'Scalar-tensor gravity: one extra field');
  card(s, 0.6, 1.3, 4.6, 1.45);
  s.addText('BRANS–DICKE ACTION', { x: 0.85, y: 1.45, w: 4.2, h: 0.3, fontFace: BF, fontSize: 11, bold: true, color: MUTED, charSpacing: 2, isTextBox: true, margin: 0 });
  s.addText(math('S = (1/16π) ∫ d^{4}x √(−g) [ φR − (ω/φ)(∂φ)^{2} ] + S_{m}', 15), { x: 0.85, y: 1.8, w: 4.25, h: 0.5, isTextBox: true, margin: 0, valign: 'middle' });
  s.addText("Newton's constant becomes a dynamical field φ", { x: 0.85, y: 2.3, w: 4.2, h: 0.3, fontFace: BF, fontSize: 12, italic: true, color: MUTED, isTextBox: true, margin: 0 });
  const facts = [['ω > 40,000', 'Cassini bound: deviations must be small in the Solar System', PN], ['−1PN', 'dipole radiation enters before the GR quadrupole, so small couplings show up', PM], ['No scalar hair', 'black holes carry no scalar charge, so neutron stars are the test', BH]];
  facts.forEach(([b, d, c], i) => {
    const y = 2.95 + i * 0.73;
    s.addText(b, { x: 0.6, y, w: 2.0, h: 0.6, fontFace: HF, fontSize: 16, bold: true, color: c, isTextBox: true, margin: 0, valign: 'middle' });
    s.addText(d, { x: 2.65, y, w: 2.6, h: 0.6, fontFace: BF, fontSize: 11.5, color: INK, isTextBox: true, margin: 0, valign: 'middle' });
  });
  s.addImage({ path: 'fig_pol3.png', x: 5.45, y: 1.35, w: 4.0, h: 4.0 * 3.6 / 5.6 });
  s.addText('A third, breathing polarisation appears', { x: 5.45, y: 4.0 + 0.0, w: 4.0, h: 0.4, fontFace: BF, fontSize: 12, color: MUTED, isTextBox: true, margin: 0, align: 'center' });

  // 19. Roadmap
  s = light(); title(s, 'Where we are heading');
  const road = [['Fundamentals', 'linearised GR, quadrupole formula', MUTED], ['PN and PM', 'multipoles, fluxes, scattering', PN], ['Scalar-tensor', 'dipole radiation, extra modes', PM], ['EOB', 'complete waveforms', EOB], ['Research', 'small calculations, shared out', BH]];
  road.forEach(([n, d, c], i) => {
    const x = 0.6 + i * 1.78;
    s.addShape(pres.shapes.CHEVRON, { x, y: 1.55, w: 1.72, h: 0.8, fill: { color: c }, line: { color: c } });
    s.addText(n, { x: x + 0.3, y: 1.55, w: 1.2, h: 0.8, align: 'center', valign: 'middle', fontFace: BF, fontSize: 10.5, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
    s.addText(d, { x: x + 0.05, y: 2.5, w: 1.6, h: 0.7, align: 'center', valign: 'top', fontFace: BF, fontSize: 11.5, color: MUTED, isTextBox: true, margin: 0 });
  });
  card(s, 0.6, 3.45, 8.75, 1.55);
  s.addText('THE GOAL', { x: 0.85, y: 3.6, w: 3, h: 0.3, fontFace: BF, fontSize: 11, bold: true, color: EOB, charSpacing: 2, isTextBox: true, margin: 0 });
  s.addText('Radiation reaction for eccentric orbits in scalar-tensor EOB, at 1.5PN, including tails.', { x: 0.85, y: 3.9, w: 8.3, h: 0.55, fontFace: HF, fontSize: 18, bold: true, color: INK, isTextBox: true, margin: 0 });
  s.addText('By the end of the club, every word of that sentence will make sense.', { x: 0.85, y: 4.45, w: 8.3, h: 0.4, fontFace: BF, fontSize: 13, italic: true, color: MUTED, isTextBox: true, margin: 0 });
  s.addNotes('Keep any mention of co-authorship tentative.');

  // 20. How the club works: 2x2
  s = light(); title(s, 'How the club will work');
  const club = [[fa.FaCalendarAlt, 'Format', 'Frequency, day and recordings: we agree today'], [fa.FaLanguage, 'Language', 'Sessions in English; discuss in Turkish or English'], [fa.FaBookOpen, 'Preparation', 'Short reading before each session'], [fa.FaHandsHelping, 'Support', 'Catch-up material for anyone newer to GR']];
  for (let i = 0; i < 4; i++) {
    const x = 0.6 + (i % 2) * 4.45, y = 1.35 + Math.floor(i / 2) * 1.9;
    card(s, x, y, 4.3, 1.65);
    await iconCircle(s, club[i][0], x + 0.25, y + 0.45, 0.75, [PN, EOB, PM, BH][i]);
    s.addText(club[i][1], { x: x + 1.25, y: y + 0.3, w: 2.85, h: 0.4, fontFace: BF, fontSize: 16, bold: true, color: INK, isTextBox: true, margin: 0 });
    s.addText(club[i][2], { x: x + 1.25, y: y + 0.7, w: 2.85, h: 0.75, fontFace: BF, fontSize: 13, color: MUTED, isTextBox: true, margin: 0, valign: 'top' });
  }

  // 21. Close
  s = pres.addSlide(); s.background = { color: DARK };
  s.addImage({ path: 'deco_chirp.png', x: 0, y: 3.55, w: 10, h: 1.6 });
  s.addText('Questions?', { x: 0.6, y: 1.4, w: 8.8, h: 1.0, fontFace: HF, fontSize: 48, bold: true, color: 'FFFFFF', isTextBox: true, margin: 0 });
  s.addText('Reading for next time will be shared in the group', { x: 0.6, y: 2.4, w: 8.8, h: 0.45, fontFace: BF, fontSize: 16, color: 'B8BCC6', isTextBox: true, margin: 0 });

  await pres.writeFile({ fileName: 'NMK Journal Club Intro.pptx' });
  console.log('ok');
})();
