import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- One binary dictionary may have a different list and a different
   decoder on every input. Union before selecting the output. -/
namespace QueryUnion
open Finset
noncomputable section

variable {I J L R K T H : Type} [Fintype I] [Fintype T] [Fintype H]
    [Fintype R] [Fintype K] [DecidableEq K] [DecidableEq L] [DecidableEq T]

/-- The input is a bit vector, and the output and data do not occur in pick. -/
structure Binary (I J L : Type) [Fintype I] (E : (I → J → ℝ) → Prop) (s : ℕ) where
  read : (I → J → ℝ) → L → ℝ
  pick : (I → Bool) → Finset L
  coeff : (I → Bool) → L → J → ℝ
  budget : ∀ x, (pick x).card ≤ s
  exactOn : ∀ x W, E W → ∀ f : J,
    ∑ l ∈ pick x, coeff x l f * read W l = ∑ i, (if x i then (1:ℝ) else 0) * W i f

variable {E : (I → J → ℝ) → Prop} {s : ℕ}

def selected (b : Binary I J L E s) (bit : T → H → I → Bool) : Finset (T × L) :=
  univ.biUnion fun t => (univ.biUnion fun h => b.pick (bit t h)).image (Prod.mk t)

omit [Fintype R] [Fintype K] [DecidableEq K] in
theorem budget (b : Binary I J L E s) (bit : T → H → I → Bool) :
    (selected b bit).card ≤ Fintype.card T * (Fintype.card H * s) := by
  unfold selected
  apply card_biUnion_le.trans
  calc
    _ ≤ ∑ _t : T, ∑ _h : H, s := by
      apply sum_le_sum
      intro t _
      apply card_image_le.trans
      apply card_biUnion_le.trans
      apply sum_le_sum
      intro h _
      exact b.budget _
    _ = _ := by simp

/-- This identity checks (3) for one outer matrix-space summand, before
    applying its output transform. The table entries are readings on Z. -/
theorem joint (b : Binary I J L E s) (bit : T → H → I → Bool) (weight : H → ℝ)
    (v : T → K → ℝ) (D : T → R → K → ℝ) (a : R → I → ℝ)
    (stage : ∀ (i : I) (r : R) (k e : K),
      (∑ t, (∑ h, weight h * (if bit t h i then (1:ℝ) else 0)) * D t r k * v t e) =
       if k = e then a r i else 0)
    (M : R → K → I → J → ℝ)
    (inside : ∀ t, E (fun i f => ∑ r, ∑ k, D t r k * M r k i f))
    (W : T × L → ℝ)
    (paid : ∀ p ∈ selected b bit,
      W p = b.read (fun i f => ∑ r, ∑ k, D p.1 r k * M r k i f) p.2)
    (e : K) (f : J) :
    (∑ t, (∑ h, weight h * ∑ l ∈ b.pick (bit t h), b.coeff (bit t h) l f * W (t,l)) *
        v t e) = ∑ r, ∑ i, a r i * M r e i f := by
  have atBit (t : T) (h : H) :
      (∑ l ∈ b.pick (bit t h), b.coeff (bit t h) l f * W (t,l)) =
      ∑ i, (if bit t h i then (1:ℝ) else 0) * ∑ r, ∑ k, D t r k * M r k i f := by
    rw [← b.exactOn _ _ (inside t)]
    apply sum_congr rfl
    intro l hl
    rw [paid (t,l) (mem_biUnion.mpr ⟨t, mem_univ _, mem_image.mpr
        ⟨l, mem_biUnion.mpr ⟨h, mem_univ _, hl⟩, rfl⟩⟩)]
  simp_rw [atBit]
  calc
    _ = ∑ t, ∑ r, ∑ i, ∑ k, ((∑ h, weight h * (if bit t h i then (1:ℝ) else 0))
          * D t r k * v t e) * M r k i f := by
      apply sum_congr rfl
      intro t _
      simp_rw [mul_sum, sum_mul]
      rw [sum_comm]
      conv_rhs => rw [sum_comm]
      apply sum_congr rfl
      intro i _
      rw [sum_comm]
      apply sum_congr rfl
      intro r _
      rw [sum_comm]
      apply sum_congr rfl
      intro k _
      apply sum_congr rfl
      intro h _
      ring
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro r _
      rw [sum_comm]
      apply sum_congr rfl
      intro i _
      rw [sum_comm]
      simp_rw [← sum_mul, stage]
      simp

#print axioms budget
#print axioms joint

end
end QueryUnion
