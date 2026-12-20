import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OrderedExtraction

/-- h is the target conditional entropy per selected block.
w is the entropy retained with the coarsened posterior. -/
theorem transfer {m h w whole c loss : ℝ}
    (charge : c = m*h-whole) (gap : loss = whole-m*w) :
    m*(h-w) = c+loss := by linarith

/-- Cutting the dependence on future observations bounds the loss.
past is the sum of report chain entropies after revealing the future. -/
theorem cut {whole kept past info : ℝ}
    (data : past ≤ kept) (chain : whole-past = info) :
    whole-kept ≤ info := by linarith

theorem obstruction {a c total η gap : ℝ}
    (good : a+c ≤ total+η/2)
    (failure : total+η < a+c+gap) : η/2 < gap := by linarith

#print axioms transfer
#print axioms cut
#print axioms obstruction
end OrderedExtraction
