import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar steps in incidence.md. -/
namespace OuterIncidence

theorem indicator (u i v j t e : ℝ) :
    u*v - t^2*e = (u-t*i)*v + t*i*(v-t*j) + t^2*(i*j-e) := by
  ring

theorem reserve {H t L G : ℝ} (ht : 0 ≤ t) (hb : 2*L ≤ G)
    (hh : -t*L ≤ H) :
    0 ≤ H + t*L ∧ 0 ≤ t*(G-2*L) := by
  exact ⟨by linarith, mul_nonneg ht (by linarith)⟩

theorem slot {e η b M : ℝ} (hel : -η ≤ e) (heu : e ≤ η)
    (hbl : -M ≤ b) (hbu : b ≤ M) :
    0 ≤ (η+e)*(M+b) ∧ 0 ≤ (η-e)*(M-b) ∧
    ((η+e)*(M+b)+(η-e)*(M-b))/2 = η*M+e*b := by
  exact ⟨mul_nonneg (by linarith) (by linarith),
         mul_nonneg (by linarith) (by linarith), by ring⟩

theorem account (H t G L s : ℝ) :
    H+t*G+t*s = (H+t*L)+t*(G-2*L)+t*(L+s) := by ring

theorem mark {x ξ δ q : ℝ} (hδ : 0 < δ) (hξ : 0 ≤ ξ) (hx : x ≤ q)
    (hq : ξ*q ≤ 1/12) : δ*(-1/3+ξ*x) < 0 := by
  exact mul_neg_of_pos_of_neg hδ (by linarith [mul_le_mul_of_nonneg_left hx hξ])

theorem cover {p q v δ ξ : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (hδ : 0 < δ)
    (hξ : 0 ≤ ξ) (hn : p+δ*(v+ξ*q) < 0) : v < 0 := by
  by_contra! h
  exact (not_le_of_gt hn) (add_nonneg hp
    (mul_nonneg hδ.le (add_nonneg h (mul_nonneg hξ hq))))

/-- A tie of both endpoint forms forces the same singleton ratio. -/
theorem tie {e a b x y z : ℝ} (he : 0 < e) (ha : 0 < a) (hb : 0 < b)
    (hx : z = e / a * x) (hy : z = e / b * y) :
    0 < e*a*b ∧ x / a = y / b ∧ z = e * (x / a) := by
  have h1 : z = e * (x/a) := by rw [hx, div_mul_eq_mul_div, mul_div_assoc]
  have h2 : z = e * (y/b) := by rw [hy, div_mul_eq_mul_div, mul_div_assoc]
  have : 0 < e*a*b := mul_pos (mul_pos he ha) hb
  exact ⟨this, mul_left_cancel₀ he.ne' (h1.symm.trans h2), h1⟩

#print axioms indicator
#print axioms reserve
#print axioms slot
#print axioms account
#print axioms mark
#print axioms cover
#print axioms tie
end OuterIncidence
