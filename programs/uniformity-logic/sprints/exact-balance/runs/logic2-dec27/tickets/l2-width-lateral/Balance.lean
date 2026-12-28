import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Algebra in the two branches of the prescribed-order argument. -/
namespace LateralBalance

open Finset

/-- Once a nonnegative residue representative is removed, divide both
coordinates by the determinant. The two coefficients below reconstruct
the prescribed order and total and are nonnegative beyond a threshold. -/
theorem fill (a b c d x y : ℤ)
    (h : 0 ≤ x) (hb : 1 ≤ b) (hd : 1 ≤ d)
    (hc : -c*y ≤ x) (ha : a*y ≤ x) :
    ∃ i j : ℤ, 0 ≤ i ∧ 0 ≤ j ∧
      i*a + j*c = (a*d+b*c)*x ∧ i*b - j*d = (a*d+b*c)*y := by
  refine ⟨d*x+c*y, b*x-a*y, ?_, ?_, ?_, ?_⟩
  · linarith only [hc, mul_le_mul_of_nonneg_right hd h]
  · linarith only [ha, mul_le_mul_of_nonneg_right hb h]
  · ring
  · ring

variable {V : Type} [Fintype V] [DecidableEq V]

/-- If the simultaneous test does not raise individual scores, it can
strictly lower the sign at at most one vertex of a balanced input with
live total at most two. The natural number of sheets is arbitrary. -/
theorem unique_loss (old test : V → ℤ)
    (bounded : ∑ v, old v ≤ 2)
    (mon : ∀ v, test v ≤ old v)
    (step : ∀ v, test v ≠ old v → test v + 2 ≤ old v)
    (sheets : ℤ) (pos : 0 < sheets)
    (cover : 0 ≤ sheets * ∑ v, test v) :
    ∀ u v, test u ≠ old u → test v ≠ old v → u = v := by
  intro u v hu hv
  by_contra different
  have nonneg : 0 ≤ ∑ v, test v := by
    by_contra! h
    exact (not_lt.mpr cover) (mul_neg_of_pos_of_neg pos h)
  have lower : 4 ≤ ∑ v, (old v - test v) := by
    calc
      (4 : ℤ) ≤ ∑ z ∈ ({u, v} : Finset V), (old z - test z) := by
        rw [sum_insert (by simp [different]), sum_singleton]
        linarith only [step u hu, step v hv]
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _)
        (fun z _ _ => sub_nonneg.mpr (mon z))
  rw [sum_sub_distrib] at lower
  linarith only [lower, nonneg, bounded]

/-- A witness with a sufficiently small deletion count supplies both directions
of periodicity. Different witnesses may use different progression steps.
Here B may be chosen to be C factorial. -/
theorem density_period (S : ℕ → Prop) (C B N : ℕ)
    (steps : ∀ d, 1 ≤ d → d ≤ C → d ∣ B)
    (pos : 0 < N) (large : 4*C ≤ N) (slack : 2*B ≤ N)
    (test : ∀ m, N ≤ m → S m → ∃ s, 4*C*s ≤ m ∧
      (m ≤ C*(s+1) ∨ ∃ a d j, a ≤ C*(s+1) ∧ 1 ≤ d ∧ d ≤ C ∧
        m = a + d*j ∧ ∀ i, S (a + d*i))) :
    ∀ n, N ≤ n → (S n ↔ S (n+B)) := by
  have progress (m : ℕ) (hm : N ≤ m) (h : S m) :
      ∃ a d j, a+B ≤ m ∧ 0 < d ∧ d ∣ B ∧
        m = a + d*j ∧ ∀ i, S (a + d*i) := by
    obtain ⟨s, hs, alt⟩ := test m hm h
    have sm : 2*(C*(s+1)) ≤ m := by linarith
    rcases alt with stop | ⟨a,d,j,ha,hd,hc,eq,ap⟩
    · omega
    · exact ⟨a,d,j, by omega, hd, steps d hd hc, eq, ap⟩
  intro n hn
  constructor
  · intro h
    obtain ⟨a,d,j,_,_,⟨k,hk⟩,eq,ap⟩ := progress n hn h
    have e : n+B = a+d*(j+k) := by rw [eq,hk]; ring
    exact e.symm ▸ ap (j+k)
  · intro h
    obtain ⟨a,d,j,ha,hd,⟨k,hk⟩,eq,ap⟩ := progress (n+B) (by omega) h
    have bound : k ≤ j := Nat.le_of_mul_le_mul_left (by omega) hd
    have e : n = a + d*(j-k) := by
      have f : d*j = d*(j-k) + d*k := by
        rw [← Nat.mul_add, Nat.sub_add_cancel bound]
      omega
    exact e.symm ▸ ap (j-k)

#print axioms density_period
#print axioms fill
#print axioms unique_loss
end LateralBalance
