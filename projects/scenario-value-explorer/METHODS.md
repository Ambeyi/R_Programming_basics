# Methods

Net value = weight × benefit − cost. Benefits must be oriented so larger values are preferable. Costs and the weighted benefits must use compatible units. Negative costs or benefits are permitted and retain their supplied meaning. This tool does not convert currencies, discount flows or infer the direction of an outcome.

Each scenario contains exactly one row for each alternative. All scenarios use the same set of at least two alternatives and receive equal weight. Shared scenario labels preserve paired comparisons; incomplete pairs and duplicate pairs fail validation. Scenario and alternative labels are stripped of surrounding whitespace. Other string labels remain case-sensitive.

For each scenario and valuation weight, identify the maximum net value. Winners receive equal shares of one when there is an exact floating-point tie. Otherwise the sole winner receives one. Average these shares across scenarios to obtain win share. Regret is the scenario maximum minus an alternative's net value. Mean regret and mean net value average over the same scenarios.

`best_expected_value` flags every alternative whose mean net value equals the maximum mean. An alternative with highest mean net value need not have the highest win share. Mean regret is minimised by the highest mean net value; their sum equals the mean scenario maximum for every alternative. Exact tie handling uses no numerical tolerance, so tiny rounding differences can affect tie classification.

Win shares describe these supplied scenarios; they are not population probabilities unless the scenario generation and weighting justify that interpretation. Results are conditional comparisons, not investment or treatment recommendations. The bundled data are fictional, with arbitrary benefit and cost units. This utility does not fit a probabilistic model or estimate uncertainty intervals.

Input numbers and valuation weights must be finite; weights must be distinct and nonnegative. Empty input, blank labels, unmatched alternatives and arithmetic overflow in scenario net value or regret raise errors. The programme retains all data in memory. Runtime and output size scale with scenarios × alternatives × valuation weights.
