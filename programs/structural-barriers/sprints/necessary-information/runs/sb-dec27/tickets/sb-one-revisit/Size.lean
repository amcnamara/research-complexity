import Markers

/-! Combine the certificates. The witnesses quantify over actual table
traces for each table and partial assignments for each realized record. -/
namespace Revisit
open Finset
open scoped Classical
noncomputable section

theorem scale (n : ℕ) (hn : 32 ≤ n) : n^2 ≤ spanSize n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases le : n ≤ 33
    · rcases (show n = 32 ∨ n = 33 by omega) with rfl|rfl <;> unfold spanSize <;> decide
    have prev := ih (n-2) (by omega) (by omega)
    unfold spanSize at prev ⊢
    rw [show (n+1)/2 = (n-2+1)/2+1 by omega,pow_succ]
    have step : (n-2+2)^2 ≤ (n-2)^2 * 2 := by
      have : 32 ≤ n-2 := by omega
      nlinarith
    rw [Nat.sub_add_cancel (by omega : 2 ≤ n)] at step
    exact step.trans (Nat.mul_le_mul_right _ prev)

theorem pairs (n C N : ℕ) (hn : 32 ≤ n) (cap : C ≤ 2*N) (small : N < n*2^n) :
    C^2 < 2^(4*n) := by
  have le : 2*n ≤ 2^n :=
    (show 2*n ≤ n^2 by nlinarith).trans ((scale n hn).trans
      (Nat.pow_le_pow_right (by decide) (by omega)))
  have lt : C < 2^(2*n) := by
    apply lt_of_lt_of_le (cap.trans_lt (Nat.mul_lt_mul_of_pos_left small (by decide)))
    rw [← Nat.mul_assoc, two_mul n, pow_add]
    exact Nat.mul_le_mul_right _ (by omega : n+n ≤ 2^n)
  have double : C^2 < (2^(2*n))^2 := by
    rw [sq,sq]
    exact (Nat.mul_le_mul_right _ lt.le).trans_lt (Nat.mul_lt_mul_of_pos_left lt (Nat.two_pow_pos _))
  rw [← pow_mul,show 2*n*2 = 4*n by omega] at double
  exact double

variable {I V W G : Type} [Fintype I] [DecidableEq I] [Fintype V]
  [Fintype G] [DecidableEq W]

theorem size (n : ℕ) (num : Fintype.card I = 2^n) (path : 2^n+1 ≤ Fintype.card G)
    (R : Records I V) (gate : R.GateEvidence W G)
    (traces : ∀ x, Nonempty (Paths R x n)) :
    n * 2^n ≤ 1352 * Fintype.card G := by
  let N := Fintype.card G
  change n * 2^n ≤ 1352*N
  by_cases hn : 32 ≤ n
  case neg =>
    exact (Nat.mul_le_mul (show n ≤ 1352 by omega) (show 2^n ≤ N by unfold N; omega))
  by_cases small : N < n*2^n
  case neg => omega
  have cap := R.capacity gate
  obtain ⟨x,hx⟩ := R.hard (4*n) (pairs _ _ _ hn cap small)
  obtain ⟨P⟩ := traces x
  have a := P.shallow num (by omega) N path cap
  have b : n * P.late.card ≤ 8*N := by
    apply Nat.le_of_mul_le_mul_right (c := n) _ (by omega)
    calc
      _ = P.late.card * n^2 := by ring
      _ ≤ P.late.card * spanSize n := Nat.mul_le_mul_left _ (scale n hn)
      _ ≤ _ := (P.deep hx).trans (Nat.mul_le_mul_right _ cap)
      _ = _ := by unfold N; ring
  have eq := P.split
  rw [num] at eq
  rw [← eq, Nat.mul_add]
  omega

#print axioms scale
#print axioms pairs
#print axioms size
end
end Revisit
