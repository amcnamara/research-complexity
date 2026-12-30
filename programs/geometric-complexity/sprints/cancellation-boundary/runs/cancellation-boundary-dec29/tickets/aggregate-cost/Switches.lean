import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MissingPorts

structure Rect where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

def flat (r : Rect) := r.a + r.d = r.b + r.c

theorem arbitraryPrice {I : Type} [Fintype I] (v : I → Rect) (w : I → ℝ)
    (l : Rect) (hl : flat l) (hv : ∀ i, flat (v i)) :
    flat ⟨l.a + ∑ i, w i * (v i).a, l.b + ∑ i, w i * (v i).b,
          l.c + ∑ i, w i * (v i).c, l.d + ∑ i, w i * (v i).d⟩ := by
  have h : (∑ i, w i * (v i).a) + (∑ i, w i * (v i).d) =
      (∑ i, w i * (v i).b) + (∑ i, w i * (v i).c) := by
    rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [← mul_add, ← mul_add, show (v i).a + (v i).d = _ from hv i]
  simp only [flat] at hl ⊢
  linarith

theorem ties (r : Rect) (h : flat r) (both : r.a = r.d)
    (hb : r.b ≤ r.a) (hc : r.c ≤ r.a) : r.b = r.a ∧ r.c = r.a := by
  unfold flat at h
  constructor <;> linarith

theorem lower (r : Rect) (h : flat r) (u err : ℝ)
    (a : |r.a| ≤ err) (b : |r.b| ≤ err) (c : |r.c| ≤ err)
    (d : |r.d-u| ≤ err) : u ≤ 4*err := by
  unfold flat at h
  linarith [(abs_le.mp a).1, (abs_le.mp b).2, (abs_le.mp c).2, (abs_le.mp d).1]

#print axioms arbitraryPrice
#print axioms ties
#print axioms lower
end MissingPorts
