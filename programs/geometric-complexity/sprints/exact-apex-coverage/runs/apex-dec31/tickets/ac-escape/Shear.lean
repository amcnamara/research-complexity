import Std

/-! Projected slope separation under a shear. Only the integral inequalities
are formalized. See holes.md for the geometry and graph cost. -/

namespace ApexShear

theorem product_large {B n r : Int} (hB : 0 ≤ B) (hn : n ≠ 0)
    (hr : r < -B ∨ B < r) : n*r < -B ∨ B < n*r := by
  rcases hr with h | h
  · by_cases hn' : 0 < n
    · have hm := Int.mul_le_mul_of_nonpos_right (show 1 ≤ n by omega) (show r ≤ 0 by omega)
      omega
    · have hm := Int.mul_le_mul_of_nonpos_right (show n ≤ -1 by omega) (show r ≤ 0 by omega)
      omega
  · by_cases hn' : 0 < n
    · have hm := Int.mul_le_mul_of_nonneg_right (show 1 ≤ n by omega) (show 0 ≤ r by omega)
      omega
    · have hm := Int.mul_le_mul_of_nonneg_right (show n ≤ -1 by omega) (show 0 ≤ r by omega)
      omega

theorem coordinate {B M a b c p : Int} (hB : 0 ≤ B) (hM : B+1 < M)
    (ha : a ≠ 0) (hb : -B ≤ b ∧ b ≤ B) (hc : c ≠ 0) (hp : 0 ≤ p ∧ p ≤ 1) :
    b + a*(p+M*c) ≠ 0 := by
  have hmc := product_large (B := B+1) (by omega) hc (r := M) (.inr hM)
  rw [Int.mul_comm c M] at hmc
  have h := product_large (r := p+M*c) hB ha (by omega)
  omega

theorem no_parallel {J : Type} {B M a : Int} (hB : 0 ≤ B) (hM : B+1 < M)
    {b c p : J → Int} (hb : ∀ i, -B ≤ b i ∧ b i ≤ B)
    (hc : ∃ i, c i ≠ 0) (hp : ∀ i, 0 ≤ p i ∧ p i ≤ 1)
    (h : ∀ i, b i + a*(p i+M*c i) = 0) : a = 0 ∧ ∀ i, b i = 0 := by
  obtain ⟨i, hi⟩ := hc
  have ha : a = 0 := by
    by_cases h0 : a = 0
    · exact h0
    · exact False.elim (coordinate hB hM h0 (hb i) hi (hp i) (h i))
  exact ⟨ha, fun j => by simpa [ha] using h j⟩

#print axioms product_large
#print axioms coordinate
#print axioms no_parallel

end ApexShear
