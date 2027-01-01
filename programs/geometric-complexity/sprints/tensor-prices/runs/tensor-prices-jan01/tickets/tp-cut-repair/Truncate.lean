import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Truncate

-- Even for a subpolytope preserving the support, the chosen upper
-- endpoint of a tie is compulsory as soon as it wins uniquely nearby.
-- Thus replacing the lower endpoint never changes the maximum value.
theorem preserve {V : Type} (admit keep : V → Prop) (score : V → ℝ)
    (a b : V) (m : ℝ) (ha : admit a) (hkeep : keep a)
    (cut : ∀ v, admit v → v ≠ b → keep v) (dom : score b ≤ score a)
    (upper : ∀ v, admit v → score v ≤ m) (hit : ∃ v, admit v ∧ score v = m) :
    ∃ v, admit v ∧ keep v ∧ score v = m := by
  obtain ⟨v, hv, hm⟩ := hit
  by_cases h : v = b
  · subst v
    exact ⟨a, ha, hkeep, le_antisymm (upper a ha) (hm ▸ dom)⟩
  · exact ⟨v, hv, cut v hv h, hm⟩

-- On the old exposed segment, pcoord is strictly smaller away from
-- the upper endpoint. The tilt keeps only that endpoint on this face.
theorem strict {V : Type} (domain : V → Prop) (c pcoord : V → ℝ)
    (a : V) (e : ℝ) (he : 0 < e)
    (upper : ∀ v, domain v → c v ≤ c a)
    (tie : ∀ v, domain v → c v = c a → v ≠ a → pcoord v < pcoord a)
    (v : V) (hv : domain v) (ne : v ≠ a)
    (cut : c v - e * pcoord v ≤ c a - e * pcoord a) : c v < c a := by
  refine lt_of_le_of_ne (upper v hv) ?_
  intro eq
  linarith [mul_lt_mul_of_pos_left (tie v hv eq ne) he]

-- One inequality caps the sum over coordinates zero at the selected
-- preimage. Minimality of the support supplies the premise expose.
theorem singleton {I : Type} (S : Finset I) (z ref : I → ℝ) (K gap : ℝ)
    (nonneg : ∀ i, 0 ≤ z i)
    (cap : ∑ i ∈ S, z i ≤ K * gap)
    (expose : (∀ i ∈ S, z i = 0) → z = ref)
    (tight : gap = 0) : z = ref := by
  apply expose
  intro i hi
  have h := Finset.single_le_sum (f := z) (fun j _ => nonneg j) hi
  rw [tight, mul_zero] at cap
  exact le_antisymm (h.trans cap) (nonneg i)

-- This uses no independence between the two component lists.
theorem common {V W : Type} (Q : V → Prop) (G : W → Prop)
    (c : V → ℝ) (y : W → ℝ) (a : V) (b : W)
    (uniq : ∀ v, Q v → v ≠ a → c v < c a)
    (bound : ∀ w, G w → y w ≤ y b)
    (v : V) (w : W) (hv : Q v) (hw : G w)
    (tight : c a + y b ≤ c v + y w) : v = a ∧ y w = y b := by
  have e : v = a := by
    by_contra ne
    linarith [uniq v hv ne, bound w hw]
  exact ⟨e, by rw [e] at tight; linarith [bound w hw]⟩

-- Both immediate neighbors are present at every designated label.
-- Equality of the labels forces the triangle's third score to win
-- strictly if z is negative. This includes all endpoint ties.
theorem tied (j u v w z : ℝ)
    (ul : 2*(j-1)*u-(j-1)^2*w ≤ 2*j*u-j^2*w)
    (ur : 2*(j+1)*u-(j+1)^2*w ≤ 2*j*u-j^2*w)
    (vl : 2*(j-1)*v-(j-1)^2*w ≤ 2*j*v-j^2*w)
    (vr : 2*(j+1)*v-(j+1)^2*w ≤ 2*j*v-j^2*w)
    (tri : w-z ≤ u-v ∨ w-z ≤ v-u) : 0 ≤ z := by
  rcases tri with h | h <;> linarith

-- Transposed off-diagonal points sum to the two centers, including
-- at coordinates with equal labels because the orientations reverse.
theorem centers (a b d p q r : ℝ)
    (ab : a+b = p) (ad : a+d = q) (bd : b+d = r) :
    a = (p+q-r)/2 := by
  linarith

#print axioms tied
#print axioms centers
#print axioms preserve
#print axioms strict
#print axioms singleton
#print axioms common
end Truncate
