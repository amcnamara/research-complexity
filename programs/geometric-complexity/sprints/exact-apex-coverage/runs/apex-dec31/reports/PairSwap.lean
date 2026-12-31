import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace ApexPairSwap

def arm (a z : ℝ) := min (max (4*z-2*a) 0) a
def penalty (a z : ℝ) := max (min (4*z-a) (4*a-4*z)) 0
def step (a m d : ℝ) := min (max (d+8*a) 0) m - min (8*a) m

theorem binaryArm (a z : ℝ) (h : penalty a z < a) :
    arm a z = 0 ∨ arm a z = a := by
  have ha : 0 < a := lt_of_le_of_lt (le_max_right _ _) h
  have ht : min (4*z-a) (4*a-4*z) < a := lt_of_le_of_lt (le_max_left _ _) h
  rcases lt_or_ge (4*z) (2*a) with h₁ | h₁
  · left
    unfold arm
    rw [max_eq_right (by linarith : 4*z-2*a ≤ 0), min_eq_left ha.le]
  · have h₂ : 3*a < 4*z := by
      by_contra! h'
      exact (not_le_of_gt ht) (le_min (by linarith) (by linarith))
    right
    exact min_eq_right (le_trans (by linarith : a ≤ 4*z-2*a) (le_max_left _ _))

theorem off (a d : ℝ) (ha : 0 ≤ a) : step a 0 d = 0 := by
  unfold step
  rw [min_eq_right (le_max_right _ _), min_eq_right (by linarith : 0 ≤ 8*a)]
  ring

theorem onArm (a d : ℝ) (ha : 0 < a) (hl : -6*a < d) (hr : d < 6*a) :
    step a (16*a) d = d ∧ 0 < d + 8*a ∧ d + 8*a < 16*a := by
  unfold step
  rw [max_eq_left (by linarith : 0 ≤ d+8*a),
    min_eq_left (by linarith : d+8*a ≤ 16*a),
    min_eq_left (by linarith : 8*a ≤ 16*a)]
  exact ⟨by ring, by linarith, by linarith⟩

theorem low (a z : ℝ) (ha : 0 < a) (hz : z ≤ 0) :
    arm a z = 0 ∧ penalty a z = 0 ∧ 4*z-a < 4*a-4*z ∧ 4*z-2*a < 0 := by
  unfold arm penalty
  rw [min_eq_left (by linarith : 4*z-a ≤ 4*a-4*z),
      max_eq_right (by linarith : 4*z-a ≤ 0),
      max_eq_right (by linarith : 4*z-2*a ≤ 0), min_eq_left ha.le]
  exact ⟨rfl, rfl, by linarith, by linarith⟩

theorem high (a z : ℝ) (ha : 0 < a) (hz : 3*a ≤ z) :
    arm a z = a ∧ penalty a z = 0 ∧ 4*a-4*z < 4*z-a ∧ a < 4*z-2*a := by
  unfold arm penalty
  rw [min_eq_right (by linarith : 4*a-4*z ≤ 4*z-a),
      max_eq_right (by linarith : 4*a-4*z ≤ 0),
      max_eq_left (by linarith : 0 ≤ 4*z-2*a),
      min_eq_right (by linarith : a ≤ 4*z-2*a)]
  exact ⟨rfl, rfl, by linarith, by linarith⟩

theorem budget {I : Type} [DecidableEq I] (useful protectedPairs : Finset I)
    (q t : ℕ) (h : protectedPairs.card ≤ q+1)
    (h' : q+t < useful.card) :
    t ≤ (useful \ protectedPairs).card := by
  have h₁ := Finset.le_card_sdiff protectedPairs useful
  omega

theorem exchange {I : Type} [DecidableEq I] (B X lost gained : Finset I)
    (hl : Disjoint lost X) (hg : gained ⊆ X) (hd : Disjoint B gained) :
    (((B \ lost) ∪ gained) ∩ X).card = (B ∩ X).card + gained.card := by
  have he : ((B \ lost) ∪ gained) ∩ X = (B ∩ X) ∪ gained := by
    ext i
    simp only [Finset.mem_inter, Finset.mem_union, Finset.mem_sdiff]
    have a : i ∈ gained → i ∈ X := fun h => hg h
    have b : i ∈ lost → i ∈ X → False := fun h h' => Finset.disjoint_left.mp hl h h'
    tauto
  rw [he]
  exact Finset.card_union_of_disjoint (Disjoint.mono_left Finset.inter_subset_left hd)

theorem surplus (r t : ℝ) (hr : 0 < r) (ht : t ≤ r/2) :
    (r+t)^2 / (4*r) ≥ t + 4*r/64 := by
  rw [ge_iff_le, le_div_iff₀ (by linarith : 0 < 4*r)]
  nlinarith [sq_nonneg (r/2-t), mul_nonneg hr.le (sub_nonneg.mpr ht)]

theorem exponent (n μ : ℝ) (h : μ ≤ n/2) :
    (μ - n/128)/64 - (1/64 - (1/64)^2/2)*μ ≤ -n/16384 := by
  linarith

#print axioms binaryArm
#print axioms off
#print axioms onArm
#print axioms low
#print axioms high
#print axioms budget
#print axioms exchange
#print axioms surplus
#print axioms exponent

end ApexPairSwap
