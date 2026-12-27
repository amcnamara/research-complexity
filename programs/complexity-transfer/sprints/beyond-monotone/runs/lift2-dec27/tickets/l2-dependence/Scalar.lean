/-! The scalar interval invariant and signed-prefix recurrence.
The proof uses neither graph hypotheses nor external results. -/
namespace Scalar

def Safe (positive : Bool) (D : Nat → Bool) (l h : Nat) : Prop :=
  (positive = true → D l = true) ∧ (positive = false → D h = false)

theorem move (positive : Bool) (D t : Nat → Bool) (l h i : Nat)
    (safe : Safe positive D l h)
    (yes : positive = true → t i = true → D i = true)
    (no : positive = false → t i = false → D (i-1) = false) :
    Safe positive D (if t i then i else l) (if t i then h else i-1) := by
  cases e : t i
  · exact ⟨safe.1, fun f => no f e⟩
  · exact ⟨fun f => yes f e, safe.2⟩

theorem leaf (positive : Bool) (D : Nat → Bool) (l : Nat)
    (safe : Safe positive D l l) : D l = positive := by
  cases positive
  · exact safe.2 rfl
  · exact safe.1 rfl

/-- Comparisons of actual and proposed prefixes are encoded as (false,false),
(false,true) or (true,true) for smaller, equal and larger. -/
def stage (lo hi p z : Bool) : Bool × Bool × Bool :=
  let t := lo || (hi && p)
  (t, lo || (t && z), t || (hi && z))

theorem mismatch (a p z : Bool) : stage a a p z = (a, a, a) := by
  revert a p z
  decide

theorem tie (p z : Bool) : stage false true p z = (p, p && z, p || z) := by
  revert p z
  decide

/-- Given any actual test population r, the clamped decision is true below
r, arbitrary at r and false above. -/
def clamp (r j : Nat) (f : Bool) : Bool :=
  decide (j < r) || (decide (j ≤ r) && f)

theorem clamp_yes {r i : Nat} (f : Nat → Bool) (h : f r = true)
    (hit : i ≤ r) : clamp r i (f i) = true := by
  by_cases eq : i = r
  · subst i
    simp [clamp, h]
  · have lt : i < r := by omega
    simp [clamp, lt]

theorem clamp_no {r i : Nat} (f : Nat → Bool) (h : f r = false)
    (miss : r < i) : clamp r (i-1) (f (i-1)) = false := by
  by_cases eq : i-1 = r
  · simp [clamp, eq, h]
  · have gt : ¬ i-1 ≤ r := by omega
    have nlt : ¬ i-1 < r := by omega
    simp [clamp, gt, nlt]

#print axioms move
#print axioms leaf
#print axioms mismatch
#print axioms tie
#print axioms clamp_yes
#print axioms clamp_no
end Scalar
