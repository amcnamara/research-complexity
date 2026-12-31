import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

/- Integer accounting across all jumps of the rectangular schedule.
   L is floor(log₂ u), d is ceil(log₂(2t)). Count the exceptional
   (fifth) symbol, so the largest layer occurs at the right endpoint. -/
namespace Costs
open Finset

def layer (d v : ℕ) := (12*d).choose v * 4^(12*d-v)
def terms (d : ℕ) := ∑ v ∈ range (2*d+1), layer d v
def rows (d : ℕ) := 2^(10*d-1)
def cols (d : ℕ) := (12*d).choose (2*d) * 2^(10*d)
def alphabet (d t : ℕ) := t*2^(22*d)+1

theorem layers (d v : ℕ) (hv : v < 2*d) :
    5*layer d v ≤ 4*layer d (v+1) := by
  have hc : 5*(12*d).choose v ≤ (12*d).choose (v+1) := by
    apply Nat.le_of_mul_le_mul_right _ (Nat.succ_pos v)
    rw [Nat.choose_succ_right_eq, Nat.mul_comm 5, Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ (by omega)
  let k := 12*d-(v+1)
  have eq : 4^(12*d-v) = 4 * 4^k := by
    rw [show 12*d-v = k+1 by dsimp [k]; omega, pow_succ']
  unfold layer
  rw [eq]
  calc
    _ = 4*(5*(12*d).choose v * 4^k) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hc)

theorem prunedTotal (d : ℕ) (hd : 0 < d) : terms d ≤ 10*rows d*cols d := by
  have bound (k : ℕ) (hk : k ≤ 2*d) :
      (∑ v ∈ range (k+1), layer d v) ≤ 5*layer d k := by
    induction k with
    | zero => simp; omega
    | succ k ih =>
      rw [sum_range_succ]
      have h := layers d k hk
      have h' := ih (by omega)
      omega
  refine (bound (2*d) le_rfl).trans_eq ?_
  have eq : 2^(10*d) = 2 * rows d := by
    unfold rows
    rw [← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ 10*d)]
  unfold layer cols
  rw [show 12*d-2*d = 10*d by omega, show 4 = (2:ℕ)*2 by decide, mul_pow, eq]
  ring

theorem margin (d : ℕ) (hd : 20 ≤ d) : 1840*d < 2^(d-4) := by
  induction d, hd using Nat.le_induction with
  | base => decide
  | succ k hk ih =>
    rw [show k+1-4 = k-4+1 by omega, pow_succ]
    omega

/-- The alphabet count is 2H+1. The same inequalities ensuring the
    simultaneous rank union bound also keep both tile edges below u. -/
theorem scale {d t L u g : ℕ} (hd : 20 ≤ d)
    (lo : 2^(d-4) ≤ L) (hi : L ≤ t) (ht : t ≤ 2^(d-1))
    (lu : 2^L ≤ u) (ul : u < 2^(L+1))
    (fits : alphabet d t ^ g ≤ u) (maximal : u < alphabet d t ^ (g+1)) :
    2*cols d < 2^t ∧ cols d ≤ u ∧ g*rows d ≤ u ∧ L ≤ 46*d*g := by
  have hl := (margin d hd).trans_le lo
  have hj : 2*cols d ≤ 2^(22*d+1) := by
    rw [pow_succ', show 22*d = 12*d + 10*d by omega, pow_add]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _
      (Nat.choose_le_two_pow _ _ (by omega : 0 < 12*d)).le)
  have hju : 2*cols d < 2^L :=
    hj.trans_lt (Nat.pow_lt_pow_right (by decide) (by omega))
  have hg : g ≤ L := by
    have hb : 2 ≤ alphabet d t := by
      have h := Nat.mul_pos (by omega : 0 < t) (Nat.pow_pos (n := 22*d) (by decide : 0 < 2))
      unfold alphabet
      omega
    have h := (Nat.pow_le_pow_left hb g).trans fits
    by_contra he
    exact Nat.not_le_of_gt (h.trans_lt ul) (Nat.pow_le_pow_right (by decide) (by omega))
  have hr : g*rows d ≤ u := by
    refine le_trans (Nat.mul_le_mul ((hg.trans hi).trans ht) (le_refl (rows d))) ?_
    unfold rows
    rw [← pow_add]
    exact (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : d-1+(10*d-1) ≤ L)).trans lu
  have ha : alphabet d t ≤ 2^(23*d) := by
    have h := Nat.mul_le_mul_right (2^(22*d)) ht
    rw [← pow_add] at h
    have h' : 2^(d-1+22*d) < 2^(23*d) :=
      Nat.pow_lt_pow_right (by decide) (by omega)
    unfold alphabet
    omega
  have h : 2^L < 2^(23*d*(g+1)) := by
    rw [pow_mul]
    exact (lu.trans_lt maximal).trans_le (Nat.pow_le_pow_left ha _)
  have hlg : L < 23*d*(g+1) := by
    by_contra he
    exact Nat.not_le_of_gt h (Nat.pow_le_pow_right (by decide) (by omega))
  refine ⟨hju.trans_le (Nat.pow_le_pow_right (by decide) hi), by omega, hr, ?_⟩
  rw [Nat.mul_add, Nat.mul_one] at hlg
  rw [Nat.mul_assoc] at hlg ⊢
  omega

/-- P,Q are ceiling counts. Only their upper rounding inequalities enter
    the budget. The lower coverage inequalities enter Bundle.readings. -/
theorem schedule {d t L u g P Q : ℕ} (hd : 20 ≤ d)
    (lo : 2^(d-4) ≤ L) (hi : L ≤ t) (ht : t ≤ 2^(d-1))
    (lu : 2^L ≤ u) (ul : u < 2^(L+1))
    (fits : alphabet d t ^ g ≤ u) (maximal : u < alphabet d t ^ (g+1))
    (hp : P*(g*rows d) ≤ u + g*rows d) (hq : Q*cols d ≤ u + cols d) :
    let s := P * (Q * terms d)
    2*cols d < 2^t ∧ L*s ≤ 1840*d*u^2 ∧ s < u^2 ∧ s*alphabet d t ^ g ≤ u^3 := by
  intro s
  obtain ⟨hj, hj', hr, hlg⟩ := scale hd lo hi ht lu ul fits maximal
  have hl := (margin d hd).trans_le lo
  have hu : 0 < u := lt_of_lt_of_le (Nat.pow_pos (by decide)) lu
  have power : 0 < u^2 := Nat.pow_pos hu
  have hs : g*s ≤ 40*u^2 := by
    calc
      _ ≤ g*(P*(Q*(10*rows d*cols d))) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _
          (prunedTotal d (by omega))))
      _ = 10*((P*(g*rows d))*(Q*cols d)) := by ring
      _ ≤ 10*((2*u)*(2*u)) := Nat.mul_le_mul_left _
        (Nat.mul_le_mul (by omega) (by omega))
      _ = _ := by ring
  have hrate : L*s ≤ 1840*d*u^2 := by
    calc
      _ ≤ 46*d*g*s := Nat.mul_le_mul_right _ hlg
      _ = 46*d*(g*s) := by ring
      _ ≤ 46*d*(40*u^2) := Nat.mul_le_mul_left _ hs
      _ = _ := by ring
  have hfast : s < u^2 := by
    have h := hrate.trans_lt (Nat.mul_lt_mul_of_pos_right hl power)
    by_contra h'
    exact Nat.not_le_of_gt h (Nat.mul_le_mul_left _ (by omega))
  refine ⟨hj, hrate, hfast, ?_⟩
  rw [show u^3 = u^2*u by ring]
  exact Nat.mul_le_mul hfast.le fits

#print axioms prunedTotal
#print axioms margin
#print axioms scale
#print axioms schedule
end Costs
