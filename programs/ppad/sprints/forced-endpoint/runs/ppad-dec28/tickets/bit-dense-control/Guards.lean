import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators

namespace Dense

/- For one fixed joint type, the two factors are normalized on all words,
   even though the actual experiment only uses this law on the type. -/
theorem typeBound {X : Type} [Fintype X]
    (part : Finset (X × X)) (p q : X → ℝ)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 ≤ q x)
    (sp : ∑ x, p x = 1) (sq : ∑ x, q x = 1)
    (w : X × X → ℝ) (cap : ℝ) (hc : 0 ≤ cap)
    (hw : ∀ z ∈ part, w z ≤ cap * (p z.1 * q z.2)) :
    ∑ z ∈ part, w z ≤ cap := by
  calc
    _ ≤ ∑ z ∈ part, cap * (p z.1 * q z.2) := Finset.sum_le_sum hw
    _ ≤ ∑ z : X × X, cap * (p z.1 * q z.2) :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (by
        intro z _ _
        exact mul_nonneg hc (mul_nonneg (hp _) (hq _)))
    _ = cap := by
      rw [Fintype.sum_prod_type]
      simp only [← Finset.mul_sum, sq, mul_one, sp]

/- The average over a shell of possible tails. Each member sees the same
   random image law there, so a shell contributes at most one fixed point
   in expectation. -/
theorem shellBound {X : Type} [Fintype X] (part : Finset X)
    (law : X → ℝ) (hl : ∀ x, 0 ≤ law x) (total : ∑ x, law x = 1)
    (fixed : X → ℝ) (onShell : ∀ u ∈ part, fixed u = law u) :
    ∑ u ∈ part, fixed u ≤ 1 := by
  calc
    _ = ∑ u ∈ part, law u := Finset.sum_congr rfl onShell
    _ ≤ ∑ u, law u := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
        (fun u _ _ => hl u)
    _ = 1 := total

variable {X I : Type} (S P : X → X) (bad : I → X → Prop)

def liftS (v : X × (I → Prop)) : X × (I → Prop) :=
  (S v.1, fun i => bad i v.1 ∧ ¬v.2 i)

def liftP (v : X × (I → Prop)) : X × (I → Prop) :=
  (P v.1, v.2)

theorem guardEdges (u : X) (h : I → Prop) :
    liftP P (liftS S bad (u,h)) = (u,h) ↔
    P (S u) = u ∧ (∀ i, ¬bad i u) ∧ h = (fun _ => False) := by
  simp only [liftP, liftS, Prod.mk.injEq]
  constructor
  · rintro ⟨hu, hh⟩
    have no (i : I) : ¬h i := by
      intro hi
      have hi' : bad i u ∧ ¬h i := Eq.mpr (congrFun hh i) hi
      exact hi'.2 hi
    refine ⟨hu, ?_, funext (fun i => propext (iff_false_intro (no i)))⟩
    exact fun i e => no i (Eq.mp (congrFun hh i) ⟨e, no i⟩)
  · rintro ⟨hu, hn, rfl⟩
    exact ⟨hu, funext (fun i => propext (by simp [hn i]))⟩

theorem liftNext (u : X) (hn : ∀ i, ¬bad i u) :
    liftS S bad (u, fun _ => False) = (S u, fun _ => False) := by
  simp only [liftS, Prod.mk.injEq, true_and]
  exact funext (fun i => propext (by simp [hn i]))

end Dense
#print axioms Dense.typeBound
#print axioms Dense.shellBound
#print axioms Dense.guardEdges
#print axioms Dense.liftNext
