import Mathlib.Data.Real.Archimedean
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace DefectGrid

noncomputable def chord (a c t : ℝ) : ℝ := (1-t)*a+t*c

theorem pivot (a c t : ℝ) (ha : 1 ≤ a) (hc : -a ≤ c) (hc' : c ≤ a)
    (ht : 1/8 ≤ t) (hu : t ≤ 1/4) :
    a/2 ≤ chord a c t ∧ chord a c t ≤ a := by
  unfold chord
  have ht0 : 0 ≤ t := by linarith
  have ha0 : 0 ≤ a := by linarith
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left hc ht0,
    mul_le_mul_of_nonneg_left hc' ht0, mul_le_mul_of_nonneg_right hu ha0]

/-- The closed inner interval sweeps at least L half-integer spacings
when G = 8 L B^2. Only the two readings enter the argument. -/
theorem sweep (a b c d G B L x y : ℝ) (hL : 0 < L) (hG : 0 < G)
    (hg : G = 8*L*B^2) (hd : 1 ≤ a*d-b*c)
    (h₀ : 0 < chord a c (1/8)) (h₁ : 0 < chord a c (1/4))
    (h₂ : chord a c (1/8) ≤ B) (h₃ : chord a c (1/4) ≤ B)
    (hx : x*chord a c (1/8) = G*chord b d (1/8))
    (hy : y*chord a c (1/4) = G*chord b d (1/4)) :
    L ≤ y-x := by
  have ident : (y-x)*(chord a c (1/8)*chord a c (1/4)) =
      G*(a*d-b*c)/8 := by
    unfold chord at hx hy ⊢
    linear_combination ((1-1/8)*a+1/8*c)*hy - ((1-1/4)*a+1/4*c)*hx
  apply le_of_mul_le_mul_right _ (mul_pos h₀ h₁)
  rw [ident]
  have bound := mul_le_mul h₂ h₃ h₁.le (h₀.le.trans h₂)
  linarith [mul_le_mul_of_nonneg_left bound hL.le, mul_le_mul_of_nonneg_left hd hG.le]

theorem largeJump (K G B D u gap det : ℝ) (hb : 1 ≤ B)
    (hd : 0 ≤ D) (hk : K = 2*(D+1)) (hg : 8*B ≤ G)
    (hu : 0 < u) (hub : u ≤ B) (hdet : 1 ≤ det)
    (h : u*gap = 2*K*G*det) : 10*D < gap := by
  have hK : 0 < K := by linarith
  have hG : 0 < G := by linarith
  have q := mul_le_mul_of_nonneg_left hdet
    (mul_pos (mul_pos (by norm_num : (0:ℝ) < 2) hK) hG).le
  apply lt_of_mul_lt_mul_left _ hu.le
  nlinarith [mul_le_mul_of_nonneg_left hg hK.le,
    mul_le_mul_of_nonneg_left hub hd, mul_nonneg hd (show 0 ≤ B by linarith)]

/-- Count distinct actual knots by injecting Fin L into their set. The
hypothesis associates each half-grid tie with a knot at that reading. -/
theorem count (x y : ℝ) (L : ℕ) (h : (L:ℝ) ≤ y-x)
    (knots : Finset ℝ) (ratio : ℝ → ℝ)
    (hit : ∀ j : ℤ, x ≤ (j:ℝ)+1/2 → (j:ℝ)+1/2 ≤ y →
      ∃ t : ↥knots, ratio t = (j:ℝ)+1/2) :
    L ≤ knots.card := by
  let j : Fin L → ℤ := fun i => ⌊x-1/2⌋+1+(i.val:ℤ)
  have witness (i : Fin L) : ∃ t : ↥knots, ratio t = ((j i):ℝ)+1/2 := by
    have lo : (0:ℝ) ≤ i.val := Nat.cast_nonneg _
    have hi : (i.val:ℝ)+1 ≤ L := by exact_mod_cast i.isLt
    apply hit
    · unfold j
      push_cast
      linarith [Int.lt_floor_add_one (x-1/2)]
    · unfold j
      push_cast
      linarith [Int.floor_le (x-1/2)]
  choose f hf using witness
  have hinj : Function.Injective f := by
    intro i k he
    have hh : ((j i):ℝ)+1/2 = ((j k):ℝ)+1/2 := by rw [← hf i, ← hf k, he]
    have hj : j i = j k := by exact_mod_cast (add_right_cancel hh)
    unfold j at hj
    omega
  simpa using Fintype.card_le_of_injective f hinj

#print axioms pivot
#print axioms sweep
#print axioms largeJump
#print axioms count

end DefectGrid
