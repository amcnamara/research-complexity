import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexGlue

/-- On each ray the support is the upper envelope of affine lines. -/
def Envelope (f : ℝ → ℝ) : Prop :=
  ∀ x, ∃ a b : ℝ, f x = a+b*x ∧ ∀ y, a+b*y ≤ f y

def extrap (f : ℝ → ℝ) (t : ℝ) : ℝ := 3*f (2*t) - 2*f (3*t)

theorem minorant {f : ℝ → ℝ} (h : Envelope f) (t : ℝ) : extrap f t ≤ f 0 := by
  obtain ⟨a,b,eq,bnd⟩ := h (2*t)
  unfold extrap
  linarith [bnd 0, bnd (3*t)]

theorem nested {f : ℝ → ℝ} (h : Envelope f) {s t : ℝ} (hs : 0 ≤ s)
    (st : s ≤ t) : extrap f t ≤ extrap f s := by
  rcases st.eq_or_lt with e | lt
  · rw [e]
  obtain ⟨a,b,eq,bnd⟩ := h (2*t)
  obtain ⟨c,d,eq',bnd'⟩ := h (3*s)
  have hp : 0 < 3*t-2*s := by linarith
  have left : (3*t-2*s)*f (2*t) ≤ t*f (2*s) + (2*t-2*s)*f (3*t) := by
    rw [eq]
    linarith [mul_le_mul_of_nonneg_left (bnd (2*s)) (by linarith : 0 ≤ t),
      mul_le_mul_of_nonneg_left (bnd (3*t)) (by linarith : 0 ≤ 2*t-2*s)]
  have right : (3*t-2*s)*f (3*s) ≤ (3*t-3*s)*f (2*s) + s*f (3*t) := by
    rw [eq']
    linarith [mul_le_mul_of_nonneg_left (bnd' (2*s)) (by linarith : 0 ≤ 3*t-3*s),
      mul_le_mul_of_nonneg_left (bnd' (3*t)) hs]
  unfold extrap
  exact le_of_mul_le_mul_left (by linarith) hp

/-- Both input pairs may have large integral scales. The last comparison
    retains coefficient one, including at zero radius. -/
def corrected (p s t : ℝ) (f : ℝ → ℝ) : ℝ :=
  p*(p*extrap f t) - (p-1)*((p+1)*extrap f s)

theorem exactScale (p s t : ℝ) (f : ℝ → ℝ) :
    corrected p s t f = extrap f t - (p-1)*(p+1)*(extrap f s - extrap f t) := by
  unfold corrected
  ring

theorem below {p s t : ℝ} {f : ℝ → ℝ} (hp : 1 ≤ p) (hs : 0 ≤ s)
    (st : s ≤ t) (h : Envelope f) : corrected p s t f ≤ f 0 := by
  rw [exactScale]
  have hz : 0 ≤ (p-1)*(p+1) :=
    mul_nonneg (by linarith) (by linarith)
  exact le_trans (sub_le_self _ (mul_nonneg hz (sub_nonneg.mpr (nested h hs st))))
    (minorant h t)

def Straight (f : ℝ → ℝ) (t : ℝ) : Prop :=
  ∃ b, ∀ u, 0 ≤ u → u ≤ 3*t → f u = f 0 + b*u

theorem onStraight {p s t : ℝ} {f : ℝ → ℝ} (hs : 0 ≤ s)
    (st : s ≤ t) (lin : Straight f t) : corrected p s t f = f 0 := by
  obtain ⟨b,h⟩ := lin
  unfold corrected extrap
  rw [h (2*s) (by linarith) (by linarith), h (3*s) (by linarith) (by linarith),
    h (2*t) (by linarith) (by linarith), h (3*t) (by linarith) (by linarith)]
  ring

theorem combine {p s t : ℝ} {f g : ℝ → ℝ} (hp : 1 ≤ p) (hs : 0 ≤ s)
    (st : s ≤ t) (hf : Envelope f) (hg : Envelope g) (h0 : f 0 = g 0)
    (one : Straight f t ∨ Straight g t) :
    max (corrected p s t f) (corrected p s t g) = f 0 := by
  apply le_antisymm
  · exact max_le (below hp hs st hf) ((below hp hs st hg).trans h0.ge)
  · rcases one with left | right
    · rw [onStraight hs st left]
      exact le_max_left _ _
    · rw [onStraight hs st right, h0]
      exact le_max_right _ _

theorem crossSum (a b c d : ℝ) :
    max (a+d) (c+b) = max (a-b) (c-d) + (b+d) := by
  rw [← max_add_add_right]
  congr 1 <;> ring

#print axioms minorant
#print axioms nested
#print axioms exactScale
#print axioms below
#print axioms onStraight
#print axioms combine
#print axioms crossSum

end ApexGlue
