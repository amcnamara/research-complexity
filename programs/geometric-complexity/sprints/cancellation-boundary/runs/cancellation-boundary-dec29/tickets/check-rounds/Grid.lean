import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! A direct uniform anti-concentration bound for one layer. The box
uses a slightly longer binary register than the simplex proof. -/

namespace MarginCheck
open Finset
variable {ι G : Type} [Fintype ι] [DecidableEq ι] [Fintype G] {B : ℕ}

abbrev Box (ι : Type) (B : ℕ) := ι → Fin (B+1)

/-- A bad slice contains at most one grid point along its pivot axis. -/
theorem slice (f : Box ι B → ℝ) (j : ι) (m : ℝ)
    (sep : ∀ x y, (∀ k, k ≠ j → x k = y k) → x ≠ y → m ≤ |f x - f y|) :
    (univ.filter fun x => 2*|f x| < m).card * (B+1) ≤ Fintype.card (Box ι B) := by
  classical
  let S := univ.filter fun x => 2*|f x| < m
  let enc (a : ↥S × Fin (B+1)) : Box ι B := Function.update a.1.val j a.2
  have inj : Function.Injective enc := by
    rintro ⟨x,u⟩ ⟨y,v⟩ eq
    have h : ∀ k, k ≠ j → x.val k = y.val k := by
      intro k hk
      simpa [enc,hk] using congrFun eq k
    have he : x.val = y.val := by
      by_contra ne
      have hx : 2*|f x.val| < m := (mem_filter.mp x.property).2
      have hy : 2*|f y.val| < m := (mem_filter.mp y.property).2
      linarith [abs_sub (f x.val) (f y.val), sep _ _ h ne]
    have uv : u = v := by simpa [enc] using congrFun eq j
    exact Prod.ext (Subtype.ext he) uv
  have hcard : Fintype.card (↥S × Fin (B+1)) ≤ Fintype.card (Box ι B) :=
    Fintype.card_le_of_injective (f := enc) inj
  rw [Fintype.card_prod, Fintype.card_coe, Fintype.card_fin] at hcard
  exact hcard

/-- One common setting works with margin half the pivot step at every
comparison, even with biases unrelated to the step size. -/
theorem common (f : G → Box ι B → ℝ) (j : G → ι) (m : G → ℝ)
    (budget : Fintype.card G ≤ B)
    (sep : ∀ g x y, (∀ k, k ≠ j g → x k = y k) → x ≠ y →
      m g ≤ |f g x - f g y|) :
    ∃ x : Box ι B, ∀ g, m g ≤ 2*|f g x| := by
  classical
  let S (g : G) := univ.filter fun x => 2*|f g x| < m g
  let N := Fintype.card (Box ι B)
  have hn : 0 < N := Fintype.card_pos
  have bound : (univ.biUnion S).card * (B+1) < N * (B+1) := calc
    _ ≤ (∑ g, (S g).card) * (B+1) := Nat.mul_le_mul_right _ card_biUnion_le
    _ = ∑ g, (S g).card * (B+1) := sum_mul _ _ _
    _ ≤ ∑ _ : G, N := sum_le_sum fun g _ => slice (f g) (j g) (m g) (sep g)
    _ = N * Fintype.card G := by simp [Nat.mul_comm]
    _ < _ := Nat.mul_lt_mul_of_pos_left (Nat.lt_succ_of_le budget) hn
  by_contra! bad
  have all : univ.biUnion S = univ := by
    apply eq_univ_of_forall
    intro x
    obtain ⟨g,hg⟩ := bad x
    exact mem_biUnion.mpr ⟨g,mem_univ _,mem_filter.mpr ⟨mem_univ _,hg⟩⟩
  rw [all,card_univ] at bound
  exact lt_irrefl _ bound

/-- Nonzero binary-register discrepancy loses by at least one, allowing
the entire zero-discrepancy face to stay tied in every block. -/
theorem loss (d z cap : ℤ) (hn : d ≠ 0) (hz : 0 ≤ z) (hc : z ≤ cap) :
    -(cap + 1) * d^2 + z*d ≤ -1 := by
  have sq : 1 ≤ d^2 := by
    rcases lt_or_gt_of_ne hn with a|a <;> nlinarith
  have a : d ≤ d^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left a hz, mul_le_mul_of_nonneg_right hc (sq_nonneg d)]

#print axioms slice
#print axioms common
#print axioms loss

end MarginCheck
