import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A layer test for multilinear functions written in the inclusion basis.
   Coefficients are real. Only the values below degree d must satisfy the
   indicated small-denominator predicate. -/
namespace EndpointDyadic
open Finset

def grid (q : ℕ) (x : ℝ) : Prop :=
  ∃ b a : ℤ, Odd b ∧ (b : ℝ) * q * x = (a : ℝ)

lemma gridZero (q : ℕ) : grid q 0 := ⟨1, 0, odd_one, by simp⟩

lemma gridAdd {q : ℕ} {x y : ℝ} (hx : grid q x) (hy : grid q y) :
    grid q (x+y) := by
  obtain ⟨b, a, hb, hx⟩ := hx
  obtain ⟨c, z, hc, hy⟩ := hy
  refine ⟨b*c, c*a + b*z, hb.mul hc, ?_⟩
  push_cast
  rw [← hx, ← hy]
  ring

lemma gridSub {q : ℕ} {x y : ℝ} (hx : grid q x) (hy : grid q y) :
    grid q (x-y) := by
  rw [sub_eq_add_neg]
  apply gridAdd hx
  obtain ⟨b, a, hb, hy⟩ := hy
  exact ⟨b, -a, hb, by rw [mul_neg, hy, Int.cast_neg]⟩

lemma gridSum {q : ℕ} {ι : Type} (s : Finset ι) (f : ι → ℝ)
    (hg : ∀ i ∈ s, grid q (f i)) : grid q (∑ i ∈ s, f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using gridZero q
  | @insert i s h ih =>
    rw [sum_insert h]
    exact gridAdd (hg _ (mem_insert_self i s))
      (ih fun j hj => hg j (mem_insert_of_mem hj))

lemma smaller (k : ℕ) (s : ℕ) (hs : 0 < s) (hle : s < 2^(k+1))
    (x : ℝ) (hx : (s : ℝ)*x = 1) : grid (2^k) x := by
  induction k generalizing s x with
  | zero =>
    norm_num at hle
    have he : s = 1 := by omega
    simp [he] at hx
    exact ⟨1, 1, odd_one, by simp [hx]⟩
  | succ k ih =>
    rcases Nat.even_or_odd s with he|ho
    · obtain ⟨l, rfl⟩ := he
      rw [pow_succ] at hle
      have hl : (l : ℝ)*(2*x) = 1 := by
        push_cast at hx
        rw [← hx]
        ring
      obtain ⟨b, a, hb, eq⟩ := ih l (by omega) (by omega) (2*x) hl
      refine ⟨b, a, hb, ?_⟩
      rw [← eq, pow_succ]
      push_cast
      ring
    · refine ⟨s, (2:ℕ)^(k+1), ?_, ?_⟩
      · exact_mod_cast ho
      · push_cast
        calc
          _ = (2:ℝ)^(k+1)*((s : ℝ)*x) := by ring
          _ = _ := by rw [hx, mul_one]

lemma cannot {q : ℕ} {x : ℝ} (hx : grid q x) (he : 2 * (q:ℝ) * x = 1) : False := by
  obtain ⟨b, a, ⟨l, hl⟩, eq⟩ := hx
  have hb : (b:ℝ) = 2 * (a:ℝ) := by
    calc
      (b:ℝ) = (b:ℝ) * (2*(q:ℝ)*x) := by rw [he, mul_one]
      _ = 2 * (a:ℝ) := by rw [← eq]; ring
  have hz : b = 2 * a := by exact_mod_cast hb
  omega

theorem layer {ι : Type} [DecidableEq ι] {d k : ℕ}
    (c H : Finset ι → ℝ)
    (eval : ∀ S, H S = ∑ T ∈ S.powerset, c T)
    (low : ∀ S : Finset ι, d ≤ S.card → c S = 0)
    (small : ∀ S : Finset ι, S.card < d →
      H S = 0 ∨ H S = -1 ∨ ∃ s : ℕ, 0 < s ∧ s < 2^(k+1) ∧ (s:ℝ)*H S = 1)
    (S : Finset ι)
    (bit : 2*((2^k:ℕ):ℝ)*H S = 0 ∨ 2*((2^k:ℕ):ℝ)*H S = 1) :
    2*((2^k:ℕ):ℝ)*H S = 0 := by
  have coeff : ∀ T, grid (2^k) (c T) := by
    intro T
    induction T using Finset.strongInductionOn with
    | _ T ih =>
      by_cases h : d ≤ T.card
      · rw [low T h]
        exact gridZero _
      have hsmall : grid (2^k) (H T) := by
        rcases small T (Nat.lt_of_not_le h) with hz | hn | ⟨s, hs, hle, he⟩
        · rw [hz]
          exact gridZero _
        · rw [hn]
          exact ⟨1, -((2^k:ℕ):ℤ), odd_one, by simp⟩
        exact smaller k s hs hle (H T) he
      have hv := eval T
      have ht : T ∈ T.powerset := mem_powerset.mpr (Subset.refl T)
      rw [← Finset.add_sum_erase _ _ ht] at hv
      have aux := gridSum (T.powerset.erase T) c (q := 2^k) (by
        intro U hU
        obtain ⟨hne, hsub⟩ := mem_erase.mp hU
        exact ih U (Finset.ssubset_iff_subset_ne.mpr ⟨mem_powerset.mp hsub, hne⟩))
      rw [hv] at hsmall
      simpa using gridSub hsmall aux
  have hh : grid (2^k) (H S) := by
    rw [eval S]
    exact gridSum _ c (fun T _ => coeff T)
  exact bit.resolve_right (cannot hh)

#print axioms layer
end EndpointDyadic
