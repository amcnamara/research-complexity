import Layers
import Mathlib.Tactic.Ring

/- Bounds after exposing high degree points. The probability law is
   specified by the mass of each inclusion event. -/
namespace HyperReview
open Finset
variable {V : Type} [DecidableEq V] [Fintype V] (H : Finset (Finset V))

def high (D : ℕ) := univ.filter fun x => H.card < D * deg H x

theorem supports (r D : ℕ) (rank : ∀ e ∈ H, e.card ≤ r) :
    (high H D).card ≤ r * D := by
  by_cases zero : H.card = 0
  · have h : H = ∅ := card_eq_zero.mp zero
    simp [h, high, deg]
  apply Nat.le_of_mul_le_mul_left _ (Nat.pos_of_ne_zero zero)
  calc
    H.card * (high H D).card = ∑ _x ∈ high H D, H.card := by simp [mul_comm]
    _ ≤ ∑ x ∈ high H D, D * deg H x :=
      sum_le_sum fun _ hx => (mem_filter.mp hx).2.le
    _ ≤ ∑ x, D * deg H x := sum_le_sum_of_subset (subset_univ _)
    _ ≤ H.card * (r * D) := by
      rw [← mul_sum]
      exact (Nat.mul_le_mul_left D (total H r rank)).trans (le_of_eq (by ring))

theorem squares (r D : ℕ) (rank : ∀ e ∈ H, e.card ≤ r) (A : Finset V)
    (small : ∀ x ∉ A, D * deg H x ≤ H.card) :
    D * ∑ x ∈ univ \ A, (deg H x)^2 ≤ r * H.card^2 := by
  rw [mul_sum]
  calc
    _ ≤ ∑ x ∈ univ \ A, H.card * deg H x := by
      refine sum_le_sum fun x hx => ?_
      rw [pow_two, ← mul_assoc]
      exact Nat.mul_le_mul_right _ (small x (mem_sdiff.mp hx).2)
    _ ≤ ∑ x, H.card * deg H x := sum_le_sum_of_subset (subset_univ _)
    _ ≤ r * H.card^2 := by
      rw [← mul_sum]
      exact (Nat.mul_le_mul_left H.card (total H r rank)).trans (le_of_eq (by ring))

def available (u : ℝ) (A R : Finset V) (e : Finset V) :=
  if e ∩ A ⊆ R then u^(e \ A).card else 0

def forecast (u : ℝ) (A R : Finset V) := ∑ e ∈ H, available u A R e

omit [Fintype V] in
theorem increasing {u : ℝ} (hu : 0 ≤ u) (A R S : Finset V)
    (h : R ∩ A ⊆ S ∩ A) :
    forecast H u A R ≤ forecast H u A S := by
  refine sum_le_sum fun e _ => ?_
  unfold available
  by_cases sub : e ∩ A ⊆ R
  · have sub' : e ∩ A ⊆ S := fun _ hx =>
      (mem_inter.mp (h (mem_inter.mpr ⟨sub hx,(mem_inter.mp hx).2⟩))).1
    rw [if_pos sub, if_pos sub']
  rw [if_neg sub]
  split <;> positivity

omit [Fintype V] in
theorem ceiling {u : ℝ} (hu : 0 ≤ u) (le : u ≤ 1) (A R : Finset V) :
    forecast H u A R ≤ H.card := by
  have h (e : Finset V) : available u A R e ≤ 1 := by
    unfold available
    split
    · exact pow_le_one₀ hu le
    · exact zero_le_one
  exact (sum_le_sum fun e _ => h e).trans (le_of_eq (by simp))

variable (p : Finset V → ℝ) (u : ℝ)

/-- The inclusion law is only needed for subsets of the exposed coordinates. -/
theorem average (A : Finset V)
    (law : ∀ T ⊆ A, ∑ R, (if T ⊆ R then p R else 0) = u^T.card) :
    ∑ R, p R * forecast H u A R = ∑ e ∈ H, u^e.card := by
  unfold forecast
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun e _ => ?_
  calc
    _ = ∑ R, (if e ∩ A ⊆ R then p R else 0) * u^(e \ A).card := by
      refine sum_congr rfl fun R _ => ?_
      unfold available
      split <;> simp
    _ = _ := by
      rw [← sum_mul, law _ inter_subset_right, ← pow_add,
        card_inter_add_card_sdiff]

theorem passMass (r : ℕ) (rank : ∀ e ∈ H, e.card ≤ r) (big : 0 < H.card)
    (hu : 0 < u) (le : u ≤ 1) (A : Finset V) (nonneg : ∀ R, 0 ≤ p R)
    (unit : ∑ R, p R = 1)
    (law : ∀ T ⊆ A, ∑ R, (if T ⊆ R then p R else 0) = u^T.card) :
    u^r/2 ≤ ∑ R, (if u^r * H.card / 2 ≤ forecast H u A R then p R else 0) := by
  let c := u^r * H.card / 2
  have lo : u^r * H.card ≤ ∑ R, p R * forecast H u A R := by
    rw [average H p u A law]
    rw [mul_comm, ← nsmul_eq_mul, ← sum_const]
    exact sum_le_sum fun e he => pow_le_pow_of_le_one hu.le le (rank e he)
  have point (R : Finset V) : p R * forecast H u A R ≤
      p R * c + (if c ≤ forecast H u A R then p R else 0) * H.card := by
    split
    · have hc : 0 ≤ c := by unfold c; positivity
      exact (mul_le_mul_of_nonneg_left (ceiling H hu.le le A R) (nonneg R)).trans
        (le_add_of_nonneg_left (mul_nonneg (nonneg R) hc))
    · rename_i no
      rw [zero_mul, add_zero]
      exact mul_le_mul_of_nonneg_left (le_of_not_ge no) (nonneg R)
  have h := lo.trans (sum_le_sum fun R _ => point R)
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, unit, one_mul] at h
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < H.card by exact_mod_cast big)
  unfold c at h
  linarith

#print axioms supports
#print axioms squares
#print axioms increasing
#print axioms ceiling
#print axioms average
#print axioms passMass
end HyperReview
