import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace Raw

/-- If e controls the transcript, and the output can still vary at a
    fixed value of e, the extreme fillings differ in that branch. -/
theorem extreme {A T : Type} [Preorder A] (C : T → A → Prop)
    (positive : ∀ t x y, x ≤ y → C t x → C t y)
    (t : T) (lo hi u v : A) (low : lo ≤ u) (high : v ≤ hi)
    (no : ¬ C t u) (yes : C t v) : ¬ C t lo ∧ C t hi := by
  exact ⟨fun h => no (positive t lo u low h), positive t v hi high yes⟩

/-- A non-pure output (not a function of this bit) supplies an
    off-edge witness for a continuation on one of the two settings. -/
theorem witness {A T : Type} (bit : A → Bool) (run : A → T) (C : T → A → Prop)
    (seed : Bool → A) (sets : ∀ b, bit (seed b) = b)
    (same : ∀ x y, bit x = bit y → run x = run y)
    (varies : ∃ u v, bit u = bit v ∧ ¬C (run u) u ∧ C (run v) v) :
    ∃ b u v, bit u = b ∧ bit v = b ∧ ¬C (run (seed b)) u ∧ C (run (seed b)) v := by
  obtain ⟨u,v,eq,h0,h1⟩ := varies
  refine ⟨bit u,u,v,rfl,eq.symm,?_,?_⟩
  · rwa [same _ u (sets (bit u))]
  · rwa [same _ v ((sets (bit u)).trans eq)]

/-- At a genuine fall, the guard answers must differ. -/
theorem forced {A T : Type} [Preorder A] (C : T → A → Prop)
    (positive : ∀ t x y, x ≤ y → C t x → C t y)
    (run : A → T) (x y : A) (le : x ≤ y) (h : C (run x) x)
    (k : ¬ C (run y) y) : run x ≠ run y := by
  intro e
  apply k
  rw [← e]
  exact positive _ _ _ le h

/-- The mean of the local correction subtracts the signed slope.
    No complementation is used in the new circuit. -/
theorem literal (r x : ℝ) (up : Bool) (forcedRead : up = false → r = 1) :
    (if up then (1-r)*x else 1) =
      (if up then x else 1-x) - (if up then r else -r)*x := by
  cases up
  · rw [forcedRead rfl]
    simp
  · simp
    linarith only

/-- Uniform relabelling sends the signed error at one chosen edge
    to a common multiple of the input weight. -/
theorem incidence (n p w r : ℝ) (mass : n*p = w) : n*(r*p) = r*w := by
  rw [← mass]
  linarith only

/-- A signed affine drift is harmless on a short interval. -/
theorem separate (y n d w z gamma e f : ℝ)
    (success : gamma ≤ y-n) (drift : |d*(w-z)| ≤ gamma/4)
    (bad : e ≤ gamma/4) (nonneg : 0 ≤ f) :
    gamma/2 ≤ (y - d*w - e) - (n - d*z - f) := by
  linarith [(abs_le.mp drift).2]

#print axioms extreme
#print axioms witness
#print axioms forced
#print axioms literal
#print axioms incidence
#print axioms separate

end Raw
