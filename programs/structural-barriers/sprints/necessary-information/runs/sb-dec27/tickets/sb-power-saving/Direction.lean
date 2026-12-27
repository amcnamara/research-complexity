import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The greedy conditional lists and selected-direction estimate in tails.md. -/
namespace Direction
open Finset
noncomputable section

variable {Ω E : Type*}

/-- The direction type may be infinite. The residual set has small
intersection with every test. Every removed state has a listed witness. -/
theorem lists [DecidableEq Ω] (s : Finset Ω) (p : Ω → ℝ)
    (hp : ∀ x, 0 ≤ p x) (bad : E → Finset Ω) {θ : ℝ} (hθ : 0 ≤ θ) :
    ∃ (l : List E) (r : Finset Ω), r ⊆ s ∧
      l.length * θ ≤ ∑ x ∈ s, p x ∧
      (∀ e, (∑ x ∈ r ∩ bad e, p x) ≤ θ) ∧
      ∀ x ∈ s, x ∉ r → ∃ e ∈ l, x ∈ bad e := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases small : ∀ e, (∑ x ∈ s ∩ bad e, p x) ≤ θ
    · exact ⟨[], s, Subset.rfl, by simpa using sum_nonneg (s := s) (fun x _ => hp x),
        small, fun _ hx hn => False.elim (hn hx)⟩
    push_neg at small
    obtain ⟨e, he⟩ := small
    let t := s ∩ bad e
    have ht : t ⊆ s := inter_subset_left
    have ne : t.Nonempty := by
      by_contra hn
      have zero : t = ∅ := not_nonempty_iff_eq_empty.mp hn
      change θ < ∑ x ∈ t, p x at he
      rw [zero, sum_empty] at he
      exact (not_lt.mpr hθ) he
    have strict : s \ t ⊂ s := by
      obtain ⟨x,hx⟩ := ne
      exact ⟨sdiff_subset, fun h => (mem_sdiff.mp (h (ht hx))).2 hx⟩
    obtain ⟨l, r, sub, paid, rest, witness⟩ := ih (s \ t) strict
    refine ⟨e :: l, r, Subset.trans sub sdiff_subset, ?_, rest, ?_⟩
    · have eq := sum_sdiff ht (f := p)
      change θ < ∑ x ∈ t, p x at he
      rw [List.length_cons, Nat.cast_add, Nat.cast_one]
      linarith only [paid, eq, he]
    · intro x hx hn
      by_cases xt : x ∈ t
      · exact ⟨e, List.mem_cons_self, (mem_inter.mp xt).2⟩
      obtain ⟨d, hd, good⟩ := witness x (mem_sdiff.mpr ⟨hx, xt⟩) hn
      exact ⟨d, List.mem_cons_of_mem e hd, good⟩

variable [Fintype Ω]

/-- z is the actual signed deviation along the selected direction.
w is the corresponding projection of the conditional mean increment.
The tower identity and its directional energy bound are hypotheses. -/
theorem removed (p m err z w : Ω → ℝ) (t b a : ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (ht : 0 ≤ t) (ha : 0 < a)
    (accuracy : ∀ i, t * (m i - err i) - 2 * err i ≤ z i)
    (loss : (∑ i, p i * err i) ≤ b)
    (tower : (∑ i, p i * z i) = ∑ i, p i * w i)
    (gain : (∑ i, p i * (w i)^2) ≤ a^2) :
    t * ((∑ i, p i * m i) - b) - 2 * b ≤ a := by
  have lower : t * ((∑ i, p i * m i) - (∑ i, p i * err i)) -
      2 * (∑ i, p i * err i) ≤ ∑ i, p i * z i := by
    rw [← sum_sub_distrib, mul_sum, mul_sum, ← sum_sub_distrib]
    apply sum_le_sum
    intro i _
    linarith only [mul_le_mul_of_nonneg_left (accuracy i) (hp i)]
  have upper : 2*a*(∑ i, p i * w i) ≤
      (∑ i, p i * (w i)^2) + a^2 * (∑ i, p i) := by
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    linarith only [mul_nonneg (hp i) (sq_nonneg (w i - a))]
  rw [one] at upper
  have hw : (∑ i, p i * w i) ≤ a := by
    apply le_of_mul_le_mul_left _ ha
    linarith only [upper, gain]
  linarith only [lower,tower,hw,loss,mul_le_mul_of_nonneg_left loss ht]

#print axioms lists
#print axioms removed
end
end Direction
