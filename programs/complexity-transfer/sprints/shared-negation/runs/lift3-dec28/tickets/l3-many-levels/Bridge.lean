import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Nat.Basic

namespace Bridge

/- Positive rank jump p; deleting a switch loses e ranks at the lower
endpoint. Both shifted copies and the bridge stay inside the lookahead. -/
theorem compensate {d p e r n t : ℕ} (pd : p ≤ d+1)
    (ed : e ≤ d) (rank : n+e = r) (inside : t < p) :
    n+(t+e) = r+t ∧ t+e ≤ 2*d+1 ∧ p ≤ 2*d+1 := by omega

/- Along the old background upper, the raised negative, the queried
positive and the endpoint copy are all squeezed between equal values.
Postprocessing need respect order only on attainable inputs. -/
theorem bridge {X A : Type} [Preorder X] [Preorder A]
    (B R : X → ℕ) (a : X → A) (mb : Monotone B) (ma : Monotone a)
    (dep : ∀ x y, B x = B y → R x = R y → a x = a y)
    {lo pos neg copy next hi : X}
    (pn : lo ≤ pos) (pc : pos ≤ copy) (ch : copy ≤ hi)
    (new : lo ≤ next) (nh : next ≤ hi)
    (nl : lo ≤ neg) (nu : neg ≤ hi)
    (flat : B lo = B hi) (pair : R pos = R neg) (same : R copy = R next) :
    a pos = a neg ∧ a pos ≤ a next := by
  have eq : ∀ x, lo ≤ x → x ≤ hi → B x = B lo := by
    intro x l h
    have left := mb l
    have right := mb h
    omega
  have z := dep pos neg ((eq pos pn (pc.trans ch)).trans (eq neg nl nu).symm) pair
  have h := dep copy next ((eq copy (pn.trans pc) ch).trans (eq next new nh).symm) same
  exact ⟨z, h ▸ ma pc⟩

/- Masking any preselected row by a uniform internal edge translation. -/
theorem translate {G : Type} [Fintype G] [AddGroup G] (f : G → ℕ) (w : G) :
    ∑ x : G, f (x + w) = ∑ x : G, f x :=
  Equiv.sum_comp (Equiv.addRight w) f

/- Charging every block of a given parity, once the comparable
concatenation is provided. cost is the count on a full switch sweep. -/
theorem charge {I : Type} [Fintype I] (visits m cost : I → ℚ)
    {C H : ℚ} (hc : 0 ≤ C) (pm : ∀ i, 0 < m i) (pc : ∀ i, 0 ≤ cost i)
    (cap : ∀ i, visits i ≤ C * m i) (chain : ∑ i, cost i ≤ H) :
    ∑ i, visits i * cost i / m i ≤ C * H := by
  calc
    _ ≤ ∑ i, C * cost i := by
      apply Finset.sum_le_sum
      intro i _
      apply (div_le_iff₀ (pm i)).2
      rw [mul_right_comm C (cost i)]
      exact mul_le_mul_of_nonneg_right (cap i) (pc i)
    _ ≤ C * H := by
      rw [← Finset.mul_sum]
      exact mul_le_mul_of_nonneg_left chain hc

#print axioms compensate
#print axioms bridge
#print axioms translate
#print axioms charge
end Bridge
