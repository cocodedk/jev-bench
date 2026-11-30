const MEDALS = ["🥇", "🥈", "🥉"];
const TIMED = "timed";
const FREE = "Free";
const BEST_VALUE = "Best value";
const TIE_NOTE = "tie broken by speed";
const PASSED = "passed";
const byId = (id) => document.getElementById(id);
const ms = (value) => (Number.isFinite(value) ? `${value.toFixed(1)} ms` : "—");

function node(tag, className, text) {
	const item = document.createElement(tag);
	if (className) item.className = className;
	if (text !== undefined) item.textContent = text;
	return item;
}

export const medal = (run, index) =>
	run.stage === TIMED && index < MEDALS.length ? MEDALS[index] : "";

export const formatPrice = (price) =>
	price === null || price === undefined
		? "—"
		: price === 0
			? FREE
			: `$${price.toFixed(3)}`;

export function badge(run, model) {
	return run.stage === TIMED && run.best_value === model.name
		? node("span", "value-badge", BEST_VALUE)
		: null;
}

function winnerLine(target, ranking) {
	const top = ranking.models[0];
	const best = ranking.models.find(
		(model) => model.name === ranking.best_value,
	);
	const detail = [
		`${top.correct_labels}/${top.planned} correct`,
		`${ms(top.median_ms)} median`,
	];
	if (ranking.tie_broken_by_speed) detail.push(TIE_NOTE);
	target.replaceChildren(
		node("span", "winner-medal", MEDALS[0]),
		node("strong", "", `Winner: ${top.label}`),
		node("span", "winner-detail", detail.join(" · ")),
	);
	if (best)
		target.append(
			node(
				"span",
				"winner-detail",
				`${BEST_VALUE}: ${best.label} · ${formatPrice(best.price_per_m)}`,
			),
		);
}

export function renderWinner(run) {
	const tile = byId("winner");
	tile.hidden = run.stage !== TIMED || run.models.length === 0;
	if (!tile.hidden) winnerLine(tile, run);
}

export function renderOverall(group) {
	const section = byId("overall");
	section.hidden = !group?.models.length;
	if (section.hidden) return;
	winnerLine(byId("overall-winner"), group);
	const body = byId("overall-body");
	body.replaceChildren();
	for (const [index, model] of group.models.entries()) {
		const tr = node("tr");
		tr.append(node("td", "", `${MEDALS[index] ?? ""} ${index + 1}`.trim()));
		const name = node("td", "", model.label);
		if (model.name === group.best_value)
			name.append(" ", node("span", "value-badge", BEST_VALUE));
		tr.append(name, node("td", "", `${model.correct_labels}/${model.planned}`));
		tr.append(
			node("td", "", ms(model.median_ms)),
			node("td", "", formatPrice(model.price_per_m)),
		);
		body.append(tr);
	}
	const head = byId("sanity-head");
	head.replaceChildren(node("th", "", "Model"));
	for (const kind of group.sanity.types) head.append(node("th", "", kind));
	for (const th of head.children) th.scope = "col";
	const passed = group.sanity.models.filter((model) =>
		group.sanity.types.every((kind) => model.outcomes[kind] === PASSED),
	).length;
	byId("sanity-count").textContent =
		` · ${passed} of ${group.sanity.models.length} models passed`;
	const rows = byId("sanity-body");
	rows.replaceChildren();
	for (const model of group.sanity.models) {
		const tr = node("tr");
		tr.append(node("td", "", model.label));
		for (const kind of group.sanity.types) {
			const outcome = model.outcomes[kind] ?? "—";
			tr.append(
				node(
					"td",
					outcome === PASSED ? "outcome-pass" : "outcome-fail",
					outcome,
				),
			);
		}
		rows.append(tr);
	}
}

export function overallSnapshot(group) {
	if (!group) throw new Error("No overall ranking published");
	return {
		group_id: group.id,
		question_types: [...group.question_types],
		tie_broken_by_speed: group.tie_broken_by_speed,
		best_value: group.best_value,
		models: group.models.map((model, index) => ({
			rank: index + 1,
			medal: MEDALS[index] ?? "",
			name: model.name,
			label: model.label,
			correct_labels: model.correct_labels,
			planned: model.planned,
			average_median_ms: model.median_ms,
			price_per_m: model.price_per_m,
		})),
		sanity: group.sanity,
	};
}
