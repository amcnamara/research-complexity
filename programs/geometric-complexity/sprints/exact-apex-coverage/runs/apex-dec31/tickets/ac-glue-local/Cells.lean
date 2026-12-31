import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar coordinates of mass, prices, wires and slot slacks. The coefficient
   of the extra center row can be negative. The geometric graph supplies the
   hypotheses on the two possible exceptions per test. -/
namespace LocalApex
open Finset
variable {I G : Type}

theorem spare (rows : Finset I) (S : Finset G) (bad : G → I) (other : I)
    (room : S.card + 2 ≤ rows.card) :
    ∃ j ∈ rows, j ≠ other ∧ ∀ g ∈ S, j ≠ bad g := by
  classical
  by_contra none
  have sub : rows ⊆ insert other (S.image bad) := by
    intro j hj
    by_cases eq : j = other
    · exact mem_insert.mpr (Or.inl eq)
    have exist : ∃ g ∈ S, bad g = j := by
      by_contra no
      exact none ⟨j,hj,eq,fun g hg same => no ⟨g,hg,same.symm⟩⟩
    exact mem_insert.mpr (Or.inr (mem_image.mpr exist))
  have h := card_le_card sub
  have a := card_insert_le other (S.image bad)
  have b : (S.image bad).card ≤ S.card := card_image_le
  omega

noncomputable def agg (p : ℝ) (s : Finset I) (f : I → ℝ) (center : ℝ) : ℝ :=
  p*(∑ j ∈ s, f j) - center

theorem split (p : ℝ) (s : Finset I) (f : I → ℝ) (center : ℝ)
    (bit : I → Prop) [DecidablePred bit] (c : Prop) [Decidable c] :
    agg p s f center =
      agg p (s.filter bit) f (if c then center else 0) +
      agg p (s.filter fun j => ¬bit j) f (if c then 0 else center) := by
  unfold agg
  have eq := sum_filter_add_sum_filter_not s bit f
  rw [← eq]
  by_cases hc : c <;> simp only [hc, if_true, if_false] <;> ring

theorem add (p : ℝ) (s : Finset I) (f g : I → ℝ) (c d : ℝ) :
    agg p s (fun i => f i + g i) (c+d) = agg p s f c + agg p s g d := by
  unfold agg
  rw [Finset.sum_add_distrib]
  ring

theorem zeroSlack (p : ℝ) (s : Finset I) (f : I → ℝ) (h : ∀ i ∈ s, f i = 0) :
    agg p s f 0 = 0 := by simp [agg, sum_eq_zero h]

theorem withoutCenter {p : ℝ} (s : Finset I) (f : I → ℝ) (hp : 0 ≤ p)
    (hn : ∀ j ∈ s, 0 ≤ f j) : 0 ≤ agg p s f 0 := by
  simpa [agg] using mul_nonneg hp (sum_nonneg hn)

theorem withCenter (rows : Finset I) (S : Finset G) (bad : G → I) (other : I)
    (room : S.card + 2 ≤ rows.card) (s : Finset I)
    (agree : ∀ j ∈ rows, (∀ g ∈ S, j ≠ bad g) → j ∈ s)
    {p center : ℝ} (hp : 0 ≤ p) (f : I → ℝ)
    (hn : ∀ j ∈ s, 0 ≤ f j)
    (dom : ∀ j ∈ rows, j ≠ other → center ≤ p*f j) :
    0 ≤ agg p s f center := by
  obtain ⟨j,hj,diff,rest⟩ := spare rows S bad other room
  have one := single_le_sum hn (agree j hj rest)
  exact sub_nonneg.mpr ((dom j hj diff).trans (mul_le_mul_of_nonneg_left one hp))

theorem positiveMass {p : ℝ} (hp : 1 < p) (s : Finset I) (j : I) (hj : j ∈ s) :
    0 < agg p s (fun _ => 1) 1 := by
  have one := single_le_sum (f := fun _ : I => (1:ℝ)) (fun _ _ => zero_le_one) hj
  have h := mul_le_mul_of_nonneg_left one (by linarith : 0 ≤ p)
  exact sub_pos.mpr (lt_of_lt_of_le hp (by simpa only [mul_one] using h))

theorem emptyMoment (p target lift : ℝ) (rows : Finset I) (offset : I → ℝ)
    (mean : (∑ j ∈ rows, offset j) = 0) :
    agg p rows (fun j => target + lift + offset j)
      (target + rows.card * p * lift) = (rows.card * p - 1)*target := by
  unfold agg
  rw [sum_add_distrib, sum_const, mean, nsmul_eq_mul]
  ring

#print axioms spare
#print axioms split
#print axioms add
#print axioms zeroSlack
#print axioms withoutCenter
#print axioms withCenter
#print axioms positiveMass
#print axioms emptyMoment
end LocalApex
