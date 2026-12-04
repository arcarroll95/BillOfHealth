const BUILDINGS = [
  ["The Ledger", "What am I paying to be here, and what did my attending earn meanwhile?"],
  ["The Physician", "Pay, hours, burnout and satisfaction by specialty."],
  ["The Condition Library", "What does this illness cost, who pays, and who gets it?"],
  ["The Neighborhood", "Income, coverage, debt and access where patients live."],
  ["Follow the Money", "Insurers, drug companies and hospitals."],
  ["Stories", "Hypothetical portraits built from real data. Never real patients."],
  ["What Changes It", "The policies behind the numbers, and what helps."],
  ["Methods & Sources", "Where every number comes from."],
  ["Your Year", "Your rotations, totals and summary."],
];

const el = (tag, attrs = {}, ...kids) => {
  const n = document.createElement(tag);
  Object.entries(attrs).forEach(([k, v]) => (n[k] = v));
  kids.forEach((k) => n.append(k));
  return n;
};
const fmt = (d) => (d && d.value != null ? d.value.toLocaleString() : "—");

document.getElementById("buildings").append(
  ...BUILDINGS.map(([name, q]) =>
    el("li", {}, el("strong", { textContent: name }), el("span", { className: "chip", textContent: "planned" }), el("br"), el("span", { className: "q", textContent: q }))
  )
);

const [conditions, sources, trials] = await Promise.all(
  ["registry/conditions.json", "registry/sources.json", "data/conditions/trials.json"].map((p) => fetch(p).then((r) => r.json()))
);

const tbody = document.querySelector("#trials tbody");
for (const c of conditions) {
  const t = trials.items[c.id];
  if (!t) continue;
  tbody.append(
    el("tr", {},
      el("td", { textContent: c.name }),
      ...["recruiting_worldwide", "recruiting_us", "recruiting_texas", "recruiting_children"].map((k) =>
        el("td", { className: "n", textContent: fmt(t[k]), title: t[k]?.query ?? "" })
      )
    )
  );
}
document.getElementById("trials-meta").textContent = `Retrieved ${trials.generated}. Search counts are approximate; hover a number to see the exact query.`;

document.getElementById("sources").append(
  ...sources.map((s) =>
    el("li", {},
      el("a", { href: s.url, textContent: s.name }),
      el("span", { className: "chip", textContent: s.status === "live" ? "live" : "planned" }),
      el("br"),
      el("span", { className: "muted small", textContent: `${s.publisher}. ${s.covers}` })
    )
  )
);
