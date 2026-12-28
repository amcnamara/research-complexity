import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace NamedMean

/-- A single mixing parameter works for a whole finite collection
of entries, with no lower bound assumed on positive base masses. -/
theorem mixEntries {ι : Type} (p q : ι → ℝ) (s : Finset ι)
    (hp : ∀ i, 0 ≤ p i) (hs : ∀ i, q i < 0 → 0 < p i) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ ∀ u, 0 ≤ u → u ≤ t →
      ∀ i ∈ s, 0 ≤ (1-u)*p i + u*q i := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1/2, by linarith, by linarith, by simp⟩
  | @insert i s _ ih =>
    obtain ⟨t, ht, ht', h⟩ := ih
    by_cases hn : q i < 0
    · have hpos := hs i hn
      have hd : 0 < p i - q i := by linarith
      refine ⟨min t (p i / (p i - q i)), lt_min ht (div_pos hpos hd),
        lt_of_le_of_lt (min_le_left _ _) ht', ?_⟩
      intro u hu hu' j hj
      obtain rfl | hj := Finset.mem_insert.mp hj
      · have hh := (le_div_iff₀ hd).mp (le_min_iff.mp hu').2
        linarith
      · exact h u hu (le_min_iff.mp hu').1 j hj
    · refine ⟨t, ht, ht', ?_⟩
      intro u hu hu' j hj
      obtain rfl | hj := Finset.mem_insert.mp hj
      · exact add_nonneg (mul_nonneg (by linarith) (hp _))
          (mul_nonneg hu (le_of_not_gt hn))
      · exact h u hu hu' j hj

/-- The continuation of the success counts in one and two positions
has vanishing split. The formula keeps the diagonal in the square. -/
theorem continued (n j j₂ : ℝ)
    (h : j = (n-1)/2) (h₂ : j₂ = j*(j-1)) :
    1+j = (n+1)/2 ∧ (n-2)*(n-1) - 2*(2*n-3)*j + 4*(j₂+j) = 0 := by
  subst j₂
  subst j
  constructor <;> ring

theorem blendCycle (n ε : ℝ) (hn : 2 < n) (he : 0 < ε) :
    let w := ε / (n-2+ε)
    0 < w ∧ w < 1 ∧
    (1-w)*(n/2+ε/2) + w = n/2 ∧ 0 < w*((n-2)*(n-1)) := by
  have hd : 0 < n-2+ε := by linarith
  have hw := div_pos he hd
  refine ⟨hw, (div_lt_one hd).mpr (by linarith), ?_,
    mul_pos hw (mul_pos (by linarith) (by linarith))⟩
  dsimp
  field_simp
  ring

/-- Carry bounds after moving the intercept of every division block. -/
theorem carry (p q a : ℤ) (e u v : ℝ)
    (ht : (p = 2 ∧ q = 1 ∧ 0 ≤ e ∧ e ≤ 1) ∨
          (p = 1 ∧ q = 3 ∧ e = 0))
    (hu : 0 ≤ u ∧ u < 1) (hv : 0 ≤ v ∧ v < 1)
    (ha : (a : ℝ) = e - p*u + q*v) : -1 ≤ a ∧ a ≤ 2 := by
  have h : -2 < (a : ℝ) ∧ (a : ℝ) < 3 := by
    rcases ht with ⟨rfl,rfl,h₁,h₂⟩ | ⟨rfl,rfl,h₁⟩ <;>
      norm_num at ha <;> constructor <;> linarith
  have h' : -2 < a ∧ a < 3 := by exact_mod_cast h
  omega

/-- Remote coverage at a second arc, tested against the same identity. -/
theorem remote (s r z sz rz zz : ℝ)
    (hs : s - 1 = r - z) (hm : sz = rz - zz)
    (hz : 0 ≤ z) (hzz : 0 ≤ zz)
    (hlo : z/2 ≤ sz) (hhi : rz ≤ r/4) :
    1 ≤ s := by linarith

/-- Sign transport after the tied first-column mass is fixed. -/
theorem unitCorner (n c a m ma w₂ aw₂ : ℝ)
    (hn : 1 < n) (hm : m = w₂) (hma : ma = aw₂)
    (hy : aw₂ = w₂) (hu : 2*c*m - a = n-1)
    (hua : 2*c*ma - a = (n-1)*a) : a = 1 := by
  have h : (n-1)*(a-1) = 0 := by
    rw [hm] at hu
    rw [hma, hy] at hua
    linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (by linarith))

#print axioms mixEntries
#print axioms continued
#print axioms blendCycle
#print axioms carry
#print axioms remote
#print axioms unitCorner

end NamedMean
