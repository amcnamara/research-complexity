import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexLayer

/-- Costed pair representation of an unrestricted signed comparison. -/
theorem paired (p n q m : ℝ) :
    max (p+m) (q+n) - (n+m) = max (p-n) (q-m) ∧
    (p+m) - (q+n) = (p-n) - (q-m) := by
  constructor
  · rw [← max_sub_sub_right]
    congr 1 <;> ring
  · ring

noncomputable def clip (u D : ℝ) := max (u-D) 0 - max (-u-D) 0

theorem zeroGuard (u : ℝ) : clip u 0 = u := by
  unfold clip
  rcases le_total 0 u with h | h
  · rw [sub_zero, sub_zero, max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
    ring
  · rw [sub_zero, sub_zero, max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
    ring

theorem dormant {u D : ℝ} (h : |u| < D) :
    u-D < 0 ∧ -u-D < 0 ∧ clip u D = 0 := by
  rw [abs_lt] at h
  have a : u-D < 0 := by linarith
  have b : -u-D < 0 := by linarith
  exact ⟨a,b, by simp [clip,max_eq_right a.le,max_eq_right b.le]⟩

/-- On the interior of a region of linearity, a nonnegative
    function zero in the middle is zero at both symmetric points. -/
theorem localZero {l r : ℝ} (hl : 0 ≤ l) (hr : 0 ≤ r) (h : l+r=0) :
    l=0 ∧ r=0 := by constructor <;> linarith

noncomputable def agreement (u v : ℝ) := max (min u v) (min (-u) (-v))

theorem agreePos {u v : ℝ} : 0 < agreement u v ↔
    (0 < u ∧ 0 < v) ∨ (u < 0 ∧ v < 0) := by
  simp [agreement,lt_max_iff,lt_min_iff]

theorem agreeMagnitude {u v d : ℝ} (h : d ≤ agreement u v) :
    (d ≤ u ∧ d ≤ v) ∨ (u ≤ -d ∧ v ≤ -d) := by
  rw [agreement, le_max_iff, le_min_iff, le_min_iff] at h
  rcases h with a | a
  · exact Or.inl a
  · right; constructor <;> linarith

theorem guard {A d P L : ℝ} (ha : 0 < A) (hp : 0 ≤ P) (hl : 0 ≤ L)
    (h : 0 < max (A*(d-P)-L) 0) :
    P < d ∧ L < A*d := by
  rw [lt_max_iff] at h
  have h₁ : 0 < A*(d-P)-L := h.resolve_right (lt_irrefl _)
  have h₂ : P < d := by
    by_contra! hd
    linarith [mul_nonpos_of_nonneg_of_nonpos ha.le (sub_nonpos.mpr hd)]
  exact ⟨h₂, by linarith [mul_nonneg ha.le hp]⟩

theorem guardOff {A d P L : ℝ} (ha : 0 ≤ A) (hp : 0 ≤ P) (hl : 0 ≤ L)
    (hd : d ≤ 0) : max (A*(d-P)-L) 0 = 0 := by
  apply max_eq_right
  linarith [mul_nonpos_of_nonneg_of_nonpos ha (by linarith : d-P ≤ 0)]

theorem rowGuard {k d P L : ℝ} (hk : 1 ≤ k) (hd : 2 < d)
    (hp : P < 1/8) (hl : L < 3*k+1) :
    L < max (16*k*(d-P)-L) 0 := by
  apply lt_of_lt_of_le _ (le_max_left _ _)
  nlinarith [mul_pos (show 0 < k by linarith) (show 0 < d-P-15/8 by linarith)]

theorem dominant {P d u v : ℝ} (ha : P < d) (hb : d ≤ |u|) (hc : |v| ≤ P) :
    (0 < u ∧ 0 < u+v) ∨ (u < 0 ∧ u+v < 0) := by
  rw [abs_le] at hc
  rw [le_abs] at hb
  rcases hb with h | h
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- The bank is linear in the bit on either entire strict neighborhood. -/
theorem bank {u q : ℝ} (h : |q| < |u|) :
    (0 < u ∧ 0 < u+q ∧ max (u+q) 0 - max u 0 = q) ∨
    (u < 0 ∧ u+q < 0 ∧ max (u+q) 0 - max u 0 = 0) := by
  rcases dominant h le_rfl le_rfl with ⟨a,b⟩ | ⟨a,b⟩
  · left
    exact ⟨a,b, by rw [max_eq_left a.le, max_eq_left b.le]; ring⟩
  · right
    exact ⟨a,b, by rw [max_eq_right a.le, max_eq_right b.le]; ring⟩

/-- One shared positive part corrects all comparisons on the two
    neighboring labels, even at arbitrarily small nonzero gap. -/
theorem adjacent (h t : ℝ) :
    (t < 0 → h - max t 0 = h) ∧ (0 < t → h - max t 0 = h-t) := by
  constructor
  · intro ht; rw [max_eq_right ht.le, sub_zero]
  · intro ht; rw [max_eq_left ht.le]

#print axioms paired
#print axioms zeroGuard
#print axioms dormant
#print axioms localZero
#print axioms agreePos
#print axioms agreeMagnitude
#print axioms guard
#print axioms guardOff
#print axioms rowGuard
#print axioms dominant
#print axioms bank
#print axioms adjacent
end ApexLayer
