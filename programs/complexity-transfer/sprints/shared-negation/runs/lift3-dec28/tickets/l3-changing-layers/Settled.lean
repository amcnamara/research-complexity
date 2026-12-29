import Mathlib.Data.Nat.Basic

/-! The table has a settled part and changing symbols. These are the
arithmetic and Boolean steps of the substitution. -/
namespace PermanentTable

/-- Every round visiting the exit has all marked entrances settled. -/
theorem before {i d j f H : ℕ}
    (stable : i ≤ f - 2*d - 3) (use : f ≤ min H (j+d)) :
    i ≤ j - d - 3 := by omega

/-- At most this many recent NOT outputs can enter directly. -/
theorem recent {i d f : ℕ} (pre : i < f) :
    i - (f - 2*d - 3) ≤ 2*d+2 := by omega

/-- Combining equal keys. -/
theorem collect (c d x : Bool) :
    ((c && x) || (d && x)) = ((c || d) && x) := by
  cases c <;> cases d <;> cases x <;> decide

/-- Combining two terms. Shared symbols use idempotent conjunction. -/
theorem product (c d x y common : Bool) :
    ((c && (x && common)) && (d && (common && y))) =
      ((c && d) && (x && common && y)) := by
  cases c <;> cases d <;> cases x <;> cases y <;> cases common <;> decide

/-- Signed slack in natural numbers, including a possibly saturated cap. -/
theorem room {u k cap inside tables visits rest : ℕ}
    (part : inside ≤ u) (fits : u + k ≤ cap) :
    u - inside + tables + visits + rest ≤ cap ↔
    tables + visits + rest ≤ cap - (u+k) + inside + k := by omega

#print axioms before
#print axioms recent
#print axioms collect
#print axioms product
#print axioms room
end PermanentTable
