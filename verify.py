"""Portfolio checks for the scoring functions in the adjacent, trusted notebook."""
import ast
from itertools import combinations, product
import json
from pathlib import Path
import unittest


def load_scoring():
    notebook = Path(__file__).with_name("MaximumIndependentSet.ipynb")
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    functions = {}
    for cell in cells:
        if cell["cell_type"] != "code":
            continue
        for node in ast.parse("".join(cell["source"])).body:
            if isinstance(node, ast.FunctionDef) and node.name in {"QUBOCost", "CostFunction"}:
                # Run only the two scoring definitions, without starting a simulation.
                module = ast.Module(body=[node], type_ignores=[])
                exec(compile(module, str(notebook), "exec"), functions)
    return functions["QUBOCost"], functions["CostFunction"]


score, mean_cost = load_scoring()


class ScoringTests(unittest.TestCase):
    def test_all_four_vertex_graphs(self):
        pairs = list(combinations(range(4), 2))
        for mask in product((0, 1), repeat=len(pairs)):
            edges = [edge for edge, present in zip(pairs, mask) if present]
            costs, feasible = {}, set()
            for bits in product((0, 1), repeat=4):
                vertices = frozenset(i for i, bit in enumerate(bits) if bit)
                costs[vertices] = score(bits, edges)
                if all(not vertices.issuperset(edge) for edge in edges):
                    feasible.add(vertices)
                    self.assertEqual(costs[vertices], -len(vertices))
            largest = max(map(len, feasible))
            expected = {s for s in feasible if len(s) == largest}
            minimum = min(costs.values())
            self.assertEqual({s for s, c in costs.items() if c == minimum}, expected, edges)

    def test_qiskit_bit_order_and_shot_weights(self):
        # Only q0 and q1 are adjacent. 011 selects both (cost 0).
        # 110 selects q1 and q2 (cost -2). Reading left-to-right swaps them.
        self.assertEqual(mean_cost({"011": 3, "110": 1}, [(0, 1)]), -0.5)


if __name__ == "__main__":
    unittest.main()
