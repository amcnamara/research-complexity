import Mathlib.Tactic

namespace LiftThree.ScoreIntervals

structure Point where
  a : ℕ
  b : ℕ

variable (X Y : Set Point)

/-- Pack n disjoint comparison intervals with right ends at most t.
    Sharing the end of one and the start of the next is permitted. -/
inductive Pack : ℕ → ℕ → Prop where
  | nil (t : ℕ) : Pack 0 t
  | step {n t : ℕ} {x y : Point} (hx : x ∈ X) (hy : y ∈ Y)
      (bad : x.a ≤ y.a) (endpt : y.b ≤ t) (prev : Pack n x.b) :
      Pack (n+1) t

def Ordered := ∀ x ∈ X, ∀ y ∈ Y, x.a ≤ y.a → x.b < y.b

variable {X Y} {n t : ℕ}

theorem extend (pack : Pack X Y n t) {u : ℕ} (tu : t ≤ u) : Pack X Y n u := by
  cases pack with
  | nil => exact .nil u
  | step hx hy bad endpt prev => exact .step hx hy bad (endpt.trans tu) prev

theorem length (ok : Ordered X Y) (pack : Pack X Y n t) : n ≤ t := by
  induction pack with
  | nil => omega
  | step hx hy bad endpt _ ih =>
    have := ok _ hx _ hy bad
    omega

/-- The transcript is read by the decoder on the two unary observations.
    No assumption of monotonicity in a negated copy of the second score. -/
theorem charge (ok : Ordered X Y) (p : Point → ℕ) (m : ℕ)
    (bound : ∀ y ∈ Y, p y ≤ m)
    (falls : ∀ x ∈ X, ∀ y ∈ Y, x.a ≤ y.a → x.b ≤ y.b → p x < p y)
    (weak : ∀ y ∈ Y, ∀ x ∈ X, y.a ≤ x.a → y.b ≤ x.b → p y ≤ p x)
    (pack : Pack X Y n t) :
    n ≤ m ∧ ∀ z ∈ X, t ≤ z.b → n ≤ p z := by
  induction pack with
  | nil => simp
  | @step n t x y hx hy bad ht _ ih =>
    have step := falls x hx y hy bad (ok x hx y hy bad).le
    have pay : n+1 ≤ p y := lt_of_le_of_lt (ih.2 x hx le_rfl) step
    refine ⟨pay.trans (bound y hy), ?_⟩
    intro z hz h
    have chain := ht.trans h
    have ord : y.a ≤ z.a := by
      by_contra! contra
      exact (Nat.not_lt.mpr chain) (ok z hz y hy contra.le)
    exact pay.trans (weak y hy z hz ord chain)

open Classical in
noncomputable def rank (X Y : Set Point) (t : ℕ) : ℕ :=
  Nat.findGreatest (fun n => Pack X Y n t) t

theorem attained : Pack X Y (rank X Y t) t := by
  classical
  exact Nat.findGreatest_spec (P := fun n => Pack X Y n t) (Nat.zero_le t) (.nil _)

theorem upper (ok : Ordered X Y) (h : Pack X Y n t) : n ≤ rank X Y t := by
  classical
  exact Nat.le_findGreatest (length ok h) h

theorem incr (ok : Ordered X Y) : Monotone (rank X Y) := by
  intro s t le
  exact upper ok (extend attained le)

theorem separate (ok : Ordered X Y) {x y : Point} (hx : x ∈ X) (hy : y ∈ Y)
    (same : rank X Y x.b = rank X Y y.b) : y.a < x.a := by
  by_contra! bad
  have h := upper ok (Pack.step hx hy bad le_rfl (attained (t := x.b)))
  omega

#print axioms length
#print axioms charge
#print axioms attained
#print axioms upper
#print axioms incr
#print axioms separate

end LiftThree.ScoreIntervals
