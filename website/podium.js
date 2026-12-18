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

const part = (root, className) => root.querySelector(`.${className}`);

function rankingRows(body, group) {
	for (const [index, model] of group.models.entries()) {
		const name = node("td", "", model.label);
		if (model.name === group.best_value)
			name.append(" ", node("span", "value-badge", BEST_VALUE));
		const tr = node("tr");
		tr.append(
			node("td", "", `${MEDALS[index] ?? ""} ${index + 1}`.trim()),
			name,
			node("td", "", `${model.correct_labels}/${model.planned}`),
			node("td", "", ms(model.median_ms)),
			node("td", "", formatPrice(model.price_per_m)),
		);
		body.append(tr);
	}
}

function sanityTable(root, sanity) {
	const head = part(root, "sanity-head");
	head.append(node("th", "", "Model"));
	for (const kind of sanity.types) head.append(node("th", "", kind));
	for (const th of head.children) th.scope = "col";
	const passed = sanity.models.filter((model) =>
		sanity.types.every((kind) => model.outcomes[kind] === PASSED),
	).length;
	part(root, "sanity-count").textContent =
		` · ${passed} of ${sanity.models.length} models passed`;
	part(root, "sanity-note").textContent =
		`Before the timed runs, each model answered ${sanity.cases} easy cases per question type. Only models that answered all ${sanity.cases * sanity.types.length} correctly took part in the timed runs.`;
	const rows = part(root, "sanity-body");
	for (const model of sanity.models) {
		const tr = node("tr");
		tr.append(node("td", "", model.label));
		for (const kind of sanity.types) {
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

export function renderOverall(groups) {
	const shown = groups.filter((group) => group.models.length);
	byId("overall").hidden = shown.length === 0;
	const sections = shown.map((group, index) => {
		const root =
			byId("overall-template").content.firstElementChild.cloneNode(true);
		const heading = part(root, "overall-heading");
		heading.id = `overall-heading-${index}`;
		root.setAttribute("aria-labelledby", heading.id);
		root.dataset.group = group.id;
		part(root, "overall-eyebrow").textContent =
			`${group.title} · run ${group.run_dates.map(day).join(" and ")}`.toUpperCase();
		part(root, "overall-caption").textContent =
			`Overall ranking across ${group.models[0].planned} answers: most correct first; equal scores go to the faster average median time`;
		winnerLine(part(root, "overall-winner"), group);
		rankingRows(part(root, "overall-body"), group);
		part(root, "sanity").hidden = group.sanity.models.length === 0;
		if (group.sanity.models.length) sanityTable(root, group.sanity);
		return root;
	});
	byId("overall-groups").replaceChildren(...sections);
}

const day = (date) =>
	new Date(date).toLocaleDateString("en-GB", {
		day: "numeric",
		month: "short",
		year: "numeric",
		timeZone: "UTC",
	});

function groupSnapshot(group) {
	return {
		group_id: group.id,
		title: group.title,
		question_types: [...group.question_types],
		run_dates: [...group.run_dates],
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

export function overallSnapshot(groups) {
	if (!groups.length) throw new Error("No overall ranking published");
	return { groups: groups.map(groupSnapshot) };
}
