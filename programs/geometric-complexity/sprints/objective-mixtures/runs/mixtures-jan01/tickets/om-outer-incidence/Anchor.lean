import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Pure contact identities used in anchor.md. -/
namespace PureContact

theorem constant {I : Type*} [DecidableEq I] (S : Finset I) (i : I) (hi : i ∈ S)
    {m : ℝ} {p : I → ℝ} {y : I → I → ℝ}
    (hm : ∑ j ∈ S, p j = (S.card : ℝ) * m)
    (hp : ∑ j ∈ S.erase i, y i j = ((S.card : ℝ)-1) * p i)
    (h : ∀ j ∈ S.erase i, y i j = p i + p j - m) :
    p i = m := by
  have hS : ((S.erase i).card : ℝ) = S.card - (1:ℝ) := by
    have hpos : 1 ≤ S.card := Finset.card_pos.mpr ⟨i,hi⟩
    rw [Finset.card_erase_of_mem hi, Nat.cast_sub hpos, Nat.cast_one]
  have hsum : (∑ j ∈ S.erase i, p j) + p i = (S.card : ℝ) * m := by
    rw [Finset.sum_erase_add _ _ hi, hm]
  rw [Finset.sum_congr rfl h, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      Finset.sum_const, Finset.sum_const, nsmul_eq_mul, nsmul_eq_mul, hS] at hp
  linarith

theorem reduced {I : Type*} [DecidableEq I] (live all : Finset I) (hl : live ⊆ all)
    (u v : I → ℝ) (h : ∀ i ∈ all, i ∉ live → v i = 0) :
    ∑ i ∈ live, u i * v i = ∑ i ∈ all, u i * v i := by
  refine Finset.sum_subset hl ?_
  intro i hi he
  rw [h i hi he, mul_zero]

theorem loss {s t j : ℝ} (hs : s^2 = s) (ht : t^2 = t) :
    (s+1-t+j-1)*(s+1-t+j-2)/2 = t*(1-s)+(s-t)*j+j*(j-1)/2 := by
  linarith

theorem face {ta tb va vb θ : ℝ} (h : ta = tb) (hp : 0 < θ) :
    (1-θ)*ta+θ*va ≤ (1-θ)*tb+θ*vb ↔ va ≤ vb := by
  rw [h, add_le_add_iff_left]
  exact ⟨fun ht => le_of_not_gt fun hg =>
    (not_lt_of_ge ht) (mul_lt_mul_of_pos_left hg hp),
    fun ht => mul_le_mul_of_nonneg_left ht hp.le⟩

theorem tilt {v a e : ℝ} (ha : a = 0) : v + e*a = v := by
  rw [ha, mul_zero, add_zero]

#print axioms constant
#print axioms reduced
#print axioms loss
#print axioms face
#print axioms tilt
end PureContact
