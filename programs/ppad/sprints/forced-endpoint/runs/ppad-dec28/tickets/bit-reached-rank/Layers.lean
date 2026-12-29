import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Tactic

/- Two consequences of Lucas's theorem for distinct characteristics.
   At a ternary distance layer only the constant term survives summation.
   A low-degree binary distance profile repeats its constant there. -/
namespace Layers
open Nat Finset
open scoped Classical

theorem digit (p n k : ℕ) [Fact p.Prime] :
    ((n.choose k : ℕ) : ZMod p) = (n%p).choose (k%p) * ((n/p).choose (k/p) : ZMod p) := by
  have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := n) (k := k) (p := p)
  rw [← ZMod.natCast_eq_natCast_iff] at h
  simpa using h

theorem binary (e l j : ℕ) (hj : j < 2^e) :
    (((l * 2^e).choose j : ℕ) : ZMod 2) = if j = 0 then 1 else 0 := by
  induction e generalizing j with
  | zero => simp only [pow_zero] at hj; simp [show j = 0 by omega]
  | succ e ih =>
    rw [pow_succ, ← mul_assoc, digit 2, Nat.mul_mod_left, Nat.mul_div_cancel _ (by decide)]
    rw [pow_succ] at hj
    rw [ih (j/2) (by omega)]
    by_cases rem : j%2 = 0
    · simp [rem, show j/2 = 0 ↔ j = 0 by omega]
    · simp [show j%2 = 1 by omega, show j ≠ 0 by omega]

theorem ternary (h m : ℕ) :
    ((m.choose (3^h-1) : ℕ) : ZMod 3) = if 3^h ∣ m+1 then 1 else 0 := by
  induction h generalizing m with
  | zero => simp
  | succ h ih =>
    have pos : 0 < 3^h := by positivity
    rw [pow_succ, digit 3, show (3^h*3-1)%3 = 2 by omega,
        show (3^h*3-1)/3 = 3^h - 1 by omega, ih]
    by_cases r : m%3 = 2
    · have eq : 3^h*3 ∣ m+1 ↔ 3^h ∣ m/3 + 1 := by
        rw [show m+1 = (m/3+1)*3 by omega]
        exact Nat.mul_dvd_mul_iff_right (by decide)
      simp [r,eq]
    · have no : ¬3^h*3 ∣ m+1 := fun p =>
        (show ¬3 ∣ m+1 by omega) (dvd_trans (dvd_mul_left _ _) p)
      simp [no,choose_eq_zero_of_lt (show m%3 < 2 by omega)]

theorem layerWeight (h L i : ℕ) (hi : i < 3^h) :
    ((((L*3^h + (3^h-1))-i).choose (3^h-1) : ℕ) : ZMod 3) =
      if i = 0 then 1 else 0 := by
  rw [ternary]
  have hd : 3^h ∣ (L+1)*3^h := dvd_mul_left _ _
  have eq : (L*3^h + (3^h-1)-i+1)+i = (L+1)*3^h := by rw [add_mul]; omega
  rw [← eq] at hd
  have iff : 3^h ∣ L*3^h + (3^h-1)-i+1 ↔ i = 0 := by
    constructor
    · intro hv
      exact Nat.eq_zero_of_dvd_of_lt ((Nat.dvd_add_right hv).mp hd) hi
    · rintro rfl
      simpa using hd
  simp only [iff]

#print axioms binary
#print axioms layerWeight

variable {I : Type} [DecidableEq I]

theorem reachedLayer (h L : ℕ) (U : Finset I) (size : U.card = L*3^h + (3^h-1))
    (C : Finset (Finset I)) (a : Finset I → ZMod 3) (P : Finset I → ZMod 3)
    (small : ∀ S ∈ C, S ⊆ U ∧ S.card < 3^h)
    (expand : ∀ X ⊆ U, P X = ∑ S ∈ C, if S ⊆ X then a S else 0)
    (atZero : P ∅ ≠ 0) :
    ∃ X ⊆ U, X.card = L*3^h ∧ P X ≠ 0 := by
  let F := powersetCard (3^h-1) U
  have single (S : Finset I) (hs : S ∈ C) :
      (∑ T ∈ F, if S ⊆ U \ T then a S else 0) = if S ⊆ ∅ then a S else 0 := by
    obtain ⟨su,lt⟩ := small _ hs
    have eq : F.filter (fun T => S ⊆ U \ T) = powersetCard (3^h-1) (U \ S) := by
      ext T
      simp only [F,mem_filter,mem_powersetCard]
      constructor
      · rintro ⟨⟨tu,ct⟩,st⟩
        exact ⟨fun x hx => mem_sdiff.mpr ⟨tu hx,fun h => (mem_sdiff.mp (st h)).2 hx⟩,ct⟩
      · rintro ⟨ts,ct⟩
        exact ⟨⟨fun x hx => (mem_sdiff.mp (ts hx)).1,ct⟩,
          fun x hx => mem_sdiff.mpr ⟨su hx,fun h => (mem_sdiff.mp (ts h)).2 hx⟩⟩
    rw [← sum_filter, eq, sum_const, card_powersetCard, card_sdiff su, size,
      nsmul_eq_mul, layerWeight h L _ lt]
    simp [ite_mul]
  apply Classical.byContradiction
  intro no
  apply atZero
  calc
    P ∅ = ∑ S ∈ C, if S ⊆ ∅ then a S else 0 := expand _ (empty_subset _)
    _ = ∑ S ∈ C, ∑ T ∈ F, if S ⊆ U \ T then a S else 0 :=
      sum_congr rfl fun S hs => (single S hs).symm
    _ = ∑ T ∈ F, P (U \ T) := by
      rw [sum_comm]
      exact sum_congr rfl fun T _ => (expand _ sdiff_subset).symm
    _ = 0 := by
      apply sum_eq_zero
      intro T ht
      obtain ⟨sub,ct⟩ := mem_powersetCard.mp ht
      exact Classical.byContradiction fun ne => no ⟨U \ T, sdiff_subset,
        by rw [card_sdiff sub, size, ct]; omega, ne⟩

theorem repeatProfile (e l : ℕ) (D : Finset ℕ) (b : ℕ → ZMod 2)
    (small : ∀ j ∈ D, j < 2^e) :
    (∑ j ∈ D, b j * (((l * 2^e).choose j : ℕ) : ZMod 2)) =
    ∑ j ∈ D, b j * (((0 : ℕ).choose j : ℕ) : ZMod 2) := by
  apply sum_congr rfl
  intro j hj
  rw [binary e l j (small _ hj)]
  by_cases z : j = 0
  · simp [z]
  · simp [z, Nat.choose_eq_zero_of_lt (show 0 < j by omega)]

#print axioms reachedLayer
#print axioms repeatProfile
end Layers
