import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SwitchTrace
open Finset

/-- If a primal and a dual part are feasible at complementary weights,
    weak duality applied to the two systems forces a bit. -/
theorem bit {n : ℕ} (x : ℝ) (b y z : Fin n → ℝ) (hx : 0 ≤ x) (hu : x ≤ 1)
    (h : ∀ i, z i ≤ x*b i) (hy : ∀ i, 0 ≤ y i)
    (cancel : ∑ i, y i*z i = 0) (contr : ∑ i, y i*b i ≤ -(1-x)) :
    x = 0 ∨ x = 1 := by
  have H : 0 ≤ x * ∑ i, y i*b i := by
    rw [← cancel, mul_sum]
    apply sum_le_sum
    intro i _
    calc y i*z i ≤ y i*(x*b i) := mul_le_mul_of_nonneg_left (h i) (hy i)
         _ = x*(y i*b i) := by ring
  rcases hx.eq_or_lt with h₁|h₁
  · exact Or.inl h₁.symm
  right
  have hh := nonneg_of_mul_nonneg_right H h₁
  linarith

/-- The selected word either stays on the surviving labels or contains
    a removed label whose entire previous family was covered. -/
theorem removal {k : ℕ} (P : Finset (Fin k) → Prop) (U L R : Finset (Fin k))
    (endcase : ∀ S ⊆ R, P (U ∪ S))
    (children : ∀ i ∈ L, i ∉ R → ∀ S ⊆ L.erase i, P (insert i U ∪ S)) :
    ∀ S ⊆ L, P (U ∪ S) := by
  intro S h
  by_cases h' : S ⊆ R
  · exact endcase S h'
  obtain ⟨i, hi, hn⟩ := not_subset.mp h'
  have e : U ∪ S = insert i U ∪ S.erase i := by
    ext j
    simp only [mem_union, mem_insert, mem_erase]
    by_cases b : j = i
    · subst j
      simp [hi]
    · simp [b]
  rw [e]
  exact children i (h hi) hn _ (erase_subset_erase _ h)

/-- Double count the incidences of the offending masks.
    The argument works for an arbitrary remaining label set. -/
theorem frequent {n k : ℕ} (I : Finset (Fin k)) (f : Fin n → Fin k → ℝ)
    (q : ℝ)
    (s : ℝ) (hn : 0 < n)
    (hits : ∀ a, s ≤ ∑ i ∈ I, f a i)
    (hI : I.Nonempty) (hc : (I.card : ℝ)*q ≤ s) :
    ∃ i ∈ I, (n : ℝ)*q ≤ ∑ a, f a i := by
  by_contra! bad
  have less : ∑ i ∈ I, ∑ a, f a i < ∑ _i ∈ I, (n : ℝ)*q :=
    sum_lt_sum_of_nonempty hI bad
  rw [sum_comm, sum_const, nsmul_eq_mul] at less
  have lower := sum_le_sum (s := univ) (fun a _ => hits a)
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at lower
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  linarith [mul_le_mul_of_nonneg_left hc hn'.le]

/-- If a closed state rejected, one smaller state must reject too.
    The state already includes its optional set and its mandatory set. -/
theorem depth {Z : Type*} (N : Z → ℕ) (ok : ℕ → Z → Prop)
    (ρ : ℝ) (hp : 0 ≤ ρ)
    (base : ∀ z, N z = 0 → ok 0 z)
    (shrink : ∀ n z, ¬ ok (n+1) z →
      ∃ w, ¬ ok n w ∧ (N w : ℝ) ≤ (N z : ℝ)*ρ)
    (n : ℕ) (z : Z) (small : (N z : ℝ)*ρ^n < 1) : ok n z := by
  induction n generalizing z with
  | zero =>
    apply base
    rw [pow_zero, mul_one] at small
    have : N z < 1 := by exact_mod_cast small
    omega
  | succ n ih =>
    by_contra h
    obtain ⟨w,hw,count⟩ := shrink n z h
    apply hw
    apply ih
    apply lt_of_le_of_lt (mul_le_mul_of_nonneg_right count (pow_nonneg hp n))
    rw [mul_assoc, ← pow_succ']
    exact small

/-- With k labels, a decreasing update is at a fixed point after k
    repetitions. No choice is made between different feasible witnesses. -/
theorem stable {k : ℕ} (T : Finset (Fin k) → Finset (Fin k))
    (smaller : ∀ L, T L ⊆ L)
    (n : ℕ) (L : Finset (Fin k)) (h : L.card ≤ n) :
    T (T^[n] L) = T^[n] L := by
  induction n generalizing L with
  | zero =>
    have he : L = ∅ := card_eq_zero.mp (by omega)
    subst L
    exact Finset.Subset.antisymm (smaller ∅) (empty_subset _)
  | succ n ih =>
    by_cases e : T L = L
    · rw [Function.iterate_fixed e]
      exact e
    rw [Function.iterate_succ_apply]
    apply ih
    have d := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨smaller L,e⟩)
    omega

#print axioms bit
#print axioms removal
#print axioms frequent
#print axioms depth
#print axioms stable
end SwitchTrace
