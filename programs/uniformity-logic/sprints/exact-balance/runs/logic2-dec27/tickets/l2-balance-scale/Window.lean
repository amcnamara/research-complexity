import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic after the one-isolate parser. N is half the order.
K is an area congruent to one, h is a fixed offset less than c.
Here 'allowed t' refers to the original, unstretched time. -/
namespace BalanceWindow

def area (L t : ℕ) := (L*t+1)^2

theorem residue (L t : ℕ) : area L t ≡ 1 [MOD L] := by
  have div : L*t ≡ 0 [MOD L] := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right L t)
  simpa [area] using (div.add_right 1).pow 2

theorem sumResidue (L : ℕ) (ts : List ℕ) :
    (ts.map (area L)).sum ≡ ts.length [MOD L] := by
  induction ts with
  | nil => exact Nat.ModEq.refl 0
  | cons t ts ih =>
    rw [List.map_cons, List.sum_cons, List.length_cons, Nat.add_comm]
    exact ih.add (residue L t)

/-- Structural premises. All cells with a successful tail give the
decomposition. If a whole tail is silent its cost depends on the corner. -/
def StructureLaw (allowed : ℕ → Prop) (L c m a d : ℕ) : Prop :=
  (d = 0 ∧ 1 ≤ a ∧ ∃ ts : List ℕ, ts.length = a ∧
     (∀ t ∈ ts, allowed t) ∧ (ts.map (area L)).sum = m) ∨
  (c ≤ d ∨ (c ≤ d+1 ∧ 1 ≤ a))

private lemma near {c m K h : ℕ} (hh : h < c)
    (lo : c*K+h < c*m+c) (hi : c*m < c*K+h+c) :
    m = K ∨ m = K+1 := by
  have low : K ≤ m := by
    by_contra! hmk
    have p := Nat.mul_le_mul_left c (show m+1 ≤ K by omega)
    rw [Nat.mul_succ] at p
    omega
  have high : m ≤ K+1 := by
    by_contra! hmk
    have p := Nat.mul_le_mul_left c (show K+1+1 ≤ m by omega)
    rw [Nat.mul_succ, Nat.mul_succ] at p
    omega
  omega

/-- A single ledger covers the scheduled order and every even order
strictly between it and the next multiple of twice the cell parameter. -/
theorem classify {allowed : ℕ → Prop} {L c K h N b m a j r d s : ℕ}
    (hc : 3 ≤ c) (hl : 2*c < L) (hh : h < c) (hk : K ≡ 1 [MOD L])
    (half : N = c*K+h) (iso : 1 ≤ j) (vote : s = if j = 1 then 1 else 0)
    (size : 2*N+a = 2*(c*m)+j+r) (count : b+a+d = c*m+s)
    (high : N ≤ b+(c-1)) (law : StructureLaw allowed L c m a d) :
    (m = K ∧ a = 1 ∧ d = 0 ∧ (∃ t, allowed t ∧ area L t = K) ∧
      ((j = 1 ∧ r = 2*h ∧ b+h = N) ∨
       (2 ≤ j ∧ 0 < h ∧ j+r = 2*h+1 ∧ b+h+1 = N))) ∨
    (h = 0 ∧ m = K ∧ j = 1 ∧ a = 1 ∧ r = 0 ∧ d+1 = c ∧ b+(c-1) = N) := by
  have is : (j = 1 ∧ s = 1) ∨ (2 ≤ j ∧ s = 0) := by split at vote <;> omega
  have pos : 1 ≤ a := by
    rcases law with ok | fail
    · exact ok.2.1
    · omega
  have adj : m = K ∨ m = K+1 := near hh (by omega) (by omega)
  rcases law with ⟨hd, _, ts, len, good, total⟩ | fail
  · left
    have md : m ≡ a [MOD L] := by
      rw [← total, ← len]
      exact sumResidue _ _
    have small : a < L := by omega
    have pair : m = K ∧ a = 1 := by
      rcases adj with same | up
      · rw [same] at md ⊢
        have ar : a ≡ 1 [MOD L] := md.symm.trans hk
        change a % L = 1 % L at ar
        rw [Nat.mod_eq_of_lt small, Nat.mod_eq_of_lt (by omega : 1 < L)] at ar
        exact ⟨rfl, ar⟩
      · rw [up] at md size
        have ar : a ≡ 2 [MOD L] := md.symm.trans (hk.add_right 1)
        change a % L = 2 % L at ar
        rw [Nat.mod_eq_of_lt small, Nat.mod_eq_of_lt (by omega : 2 < L)] at ar
        rw [Nat.mul_succ] at size
        omega
    obtain ⟨rfl, rfl⟩ := pair
    refine ⟨rfl, rfl, hd, ?_, by omega⟩
    obtain ⟨t, ht⟩ := List.length_eq_one_iff.mp len
    subst ts
    exact ⟨t, good _ (by simp), by simpa using total⟩
  · right
    rcases adj with same | up
    · subst m
      omega
    · subst m
      rw [Nat.mul_succ] at size count
      omega

theorem cornerCount {c K b : ℕ} (hc : 1 ≤ c) (hk : 1 ≤ K)
    (votes : b = c*(K-1)+1) : b+(c-1) = c*K := by
  have h := Nat.mul_sub_left_distrib c K 1
  rw [Nat.mul_one] at h
  have big := Nat.le_mul_of_pos_right c hk
  omega

#print axioms sumResidue
#print axioms classify
#print axioms cornerCount
end BalanceWindow
