import Witness
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
Count complete finite arrays, with no probability space or randomness in the
circuit. A row is a word on k+1 symbols. Its mask consists of the zeros.
-/
namespace Cover
open Witness Finset Real
variable {m k J : ℕ}

abbrev Row (m k : ℕ) := Fin m → Fin (k+1)
abbrev ArrayOf (m k J : ℕ) := Fin J → Row m k

def mask (w : Row m k) : Word m := univ.filter fun i => w i = 0

def options (k : ℕ) (S : Word m) (i t : Fin m) : Finset (Fin (k+1)) :=
  if i = t then {0} else if t ∈ S then univ.erase 0 else univ

def good (k : ℕ) (S : Word m) (i : Fin m) : Finset (Row m k) :=
  Fintype.piFinset (options k S i)

theorem separates {S : Word m} {i : Fin m} (out : i ∉ S)
    {w : Row m k} (h : w ∈ good k S i) :
    i ∈ mask w ∧ Disjoint S (mask w) := by
  have row := Fintype.mem_piFinset.mp h
  constructor
  · simpa [options, mask] using row i
  · apply disjoint_left.mpr
    intro t ht
    have ne : i ≠ t := by rintro rfl; contradiction
    simpa [options, ne, ht, mask] using row t

theorem fraction (k : ℕ) {S : Word m} {i : Fin m} (out : i ∉ S) :
    ((good k S i).card : ℝ) / (Fintype.card (Row m k) : ℝ) =
    (1 / (k+1 : ℝ)) * ((k : ℝ)/(k+1)) ^ S.card := by
  have size : (Fintype.card (Row m k) : ℝ) = ∏ _ : Fin m, (k+1 : ℝ) := by
    simp [Row, Fintype.card_fun]
  rw [size, good, Fintype.card_piFinset, Nat.cast_prod, ← prod_div_distrib]
  let A := fun t : Fin m => if i = t then 1/(k+1 : ℝ) else 1
  let B := fun t : Fin m => if t ∈ S then (k : ℝ)/(k+1) else 1
  have factor (t : Fin m) :
      ((options k S i t).card : ℝ) / (k+1) = A t * B t := by
    by_cases it : i = t
    · subst t
      simp [options, A, B, out]
    by_cases ht : t ∈ S
    · simp [options, A, B, it, ht, card_erase_of_mem]
    · simp [options, A, B, it, ht]
      exact div_self (by positivity)
  simp_rw [factor]
  rw [prod_mul_distrib]
  unfold A B
  rw [prod_ite_eq _ _ (fun _ => 1/(k+1 : ℝ)), prod_ite_mem _ _ (fun _ => (k : ℝ)/(k+1))]
  simp [div_pow]

noncomputable def length (m k : ℕ) := ⌈exp 1 * (k+1 : ℝ) * log (2*m)⌉₊

theorem density (hk : 1 ≤ k) {S : Word m} (small : S.card ≤ k)
    {i : Fin m} (out : i ∉ S) :
    1 / (exp 1 * (k+1 : ℝ)) ≤
    ((good k S i).card : ℝ) / (Fintype.card (Row m k) : ℝ) := by
  rw [fraction k out]
  have pos : 0 < (k : ℝ) := by exact_mod_cast (show 0 < k by omega)
  have h : (((k : ℝ)+1)/k)^k ≤ exp 1 := by
    calc
      _ = (1/(k : ℝ)+1)^k := by congr 1; field_simp; ring
      _ ≤ (exp (1/(k : ℝ)))^k :=
        pow_le_pow_left₀ (by positivity) (add_one_le_exp _) _
      _ = exp 1 := by rw [← Real.exp_nat_mul]; field_simp
  have u : 1 / exp 1 ≤ ((k : ℝ)/(k+1))^k := by
    have low := one_div_le_one_div_of_le (by positivity) h
    rw [← one_div_pow, one_div (_ / _), inv_div] at low
    exact low
  have v := pow_le_pow_of_le_one (show 0 ≤ (k : ℝ)/(k+1) by positivity)
    (by rw [div_le_one (by positivity)]; linarith) small
  rw [mul_comm (exp 1), ← one_div_mul_one_div]
  exact mul_le_mul_of_nonneg_left (u.trans v) (by positivity)

def miss (k : ℕ) (S : Word m) (i : Fin m) : Finset (Row m k) :=
  univ \ good k S i

theorem risk (hm : 1 ≤ m) (hk : 1 ≤ k) (hJ : length m k ≤ J)
    {S : Word m} (small : S.card ≤ k) {i : Fin m} (out : i ∉ S) :
    2*m * (miss k S i).card ^ J ≤ Fintype.card (Row m k) ^ J := by
  let E := exp 1 * (k+1 : ℝ)
  let D := (Fintype.card (Row m k) : ℝ)
  let M := ((miss k S i).card : ℝ)
  have ep : 0 < E := by unfold E; positivity
  have mp : 0 < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
  have dp : 0 < D := by
    unfold D
    exact_mod_cast Fintype.card_pos (α := Row m k)
  have add : M + (good k S i).card = D := by
    unfold M D miss
    exact_mod_cast (card_sdiff_add_card_eq_card
      (subset_univ (good k S i))).trans card_univ
  have rate : M/D ≤ exp (-(1/E)) := by
    calc
      M/D = 1 - (good k S i).card / D := by
        rw [eq_sub_iff_add_eq, ← add_div, add, div_self dp.ne']
      _ ≤ -(1/E) + 1 := by
        have bound : 1/E ≤ (good k S i).card / D := density hk small out
        linarith
      _ ≤ _ := Real.add_one_le_exp _
  have cap : log (2*m) ≤ (J : ℝ)/E := by
    rw [le_div_iff₀ ep, mul_comm]
    exact (Nat.ceil_le.mp hJ)
  have powered : M^J / D^J ≤ (2*(m : ℝ))⁻¹ := by
    calc
      M^J / D^J = (M/D)^J := (div_pow _ _ _).symm
      _ ≤ exp (-(1/E)) ^ J :=
        pow_le_pow_left₀ (div_nonneg (by unfold M; positivity) dp.le) rate _
      _ = exp (-((J : ℝ)/E)) := by rw [← Real.exp_nat_mul, mul_neg, mul_one_div]
      _ ≤ exp (-log (2*m)) := Real.exp_le_exp.mpr (neg_le_neg cap)
      _ = _ := by rw [Real.exp_neg, Real.exp_log (by positivity)]
  rw [← one_div] at powered
  have r := (div_le_div_iff₀ (pow_pos dp J) (by positivity)).mp powered
  rw [one_mul, mul_comm] at r
  unfold M D at r
  exact_mod_cast r

/-- All n-tuples drawn from a specified subcollection. -/
def repeatSet {α : Type} (n : ℕ) (s : Finset α) : Finset (Fin n → α) :=
  Fintype.piFinset fun _ => s

theorem repeatCard {α : Type} (n : ℕ) (s : Finset α) :
    (repeatSet n s).card = s.card ^ n := Fintype.card_piFinset_const s n

def bad (k J : ℕ) (S : Word m) : Finset (ArrayOf m k J) :=
  Sᶜ.biUnion fun i => repeatSet J (miss k S i)

/-- The union over outsiders is inside the amplification over arrays. -/
theorem half (hm : 1 ≤ m) (hk : 1 ≤ k) (hJ : length m k ≤ J)
    {S : Word m} (small : S.card ≤ k) :
    2 * (bad k J S).card ≤ Fintype.card (ArrayOf m k J) := by
  let D := Fintype.card (Row m k) ^ J
  have all : Fintype.card (ArrayOf m k J) = D := by
    simp [D, ArrayOf, Fintype.card_fun]
  rw [all]
  refine Nat.le_of_mul_le_mul_left (c := m) ?_ hm
  rw [← mul_assoc, mul_comm m 2]
  calc
    _ ≤ 2*m * ∑ i ∈ Sᶜ, (repeatSet J (miss k S i)).card :=
      Nat.mul_le_mul_left _ card_biUnion_le
    _ ≤ ∑ _i ∈ Sᶜ, D := by
      rw [mul_sum]
      refine sum_le_sum fun i hi => ?_
      rw [repeatCard]
      exact risk hm hk hJ small (mem_compl.mp hi)
    _ ≤ m * D := by
      rw [sum_const, smul_eq_mul]
      exact Nat.mul_le_mul_right _ (by simp [card_compl])

theorem pass {S : Word m} {u : ArrayOf m k J} (ok : u ∉ bad k J S) :
    Sep (fun j => mask (u j)) S := by
  intro i hi
  by_contra failed
  apply ok
  refine mem_biUnion.mpr ⟨i, mem_compl.mpr hi, Fintype.mem_piFinset.mpr ?_⟩
  intro j
  exact mem_sdiff.mpr ⟨mem_univ _, fun h => failed ⟨j, separates hi h⟩⟩

/-- A single family of m+1 dictionaries suffices simultaneously, with the
    exact rounded value of J. Empty witnesses and empty complements are allowed. -/
theorem simultaneous (hm : 1 ≤ m) (hk : 1 ≤ k) (hJ : length m k ≤ J) :
    ∃ books : Fin (m+1) → Book m J,
      ∀ S : Word m, S.card ≤ k → ∃ b, Sep (books b) S := by
  let pool := ((univ : Word m).powerset).filter (fun S => S.card ≤ k)
  let fail := pool.biUnion fun S => repeatSet (m+1) (bad k J S)
  let D := Fintype.card (ArrayOf m k J)
  have all : (univ : Finset (Fin (m+1) → ArrayOf m k J)).card = D^(m+1) := by
    simp only [card_univ, Fintype.card_fun, Fintype.card_fin, D]
  have num : pool.card ≤ 2^m := by
    refine (card_filter_le _ _).trans ?_
    simp
  have rate : 2^(m+1) * fail.card ≤ 2^m * D^(m+1) := by
    calc
      _ ≤ 2^(m+1) * ∑ S ∈ pool, (repeatSet (m+1) (bad k J S)).card :=
        Nat.mul_le_mul_left _ card_biUnion_le
      _ ≤ ∑ _S ∈ pool, D^(m+1) := by
        rw [mul_sum]
        refine sum_le_sum fun S h => ?_
        rw [repeatCard, ← mul_pow]
        exact Nat.pow_le_pow_left (half hm hk hJ (mem_filter.mp h).2) _
      _ ≤ _ := by
        rw [sum_const, smul_eq_mul]
        exact Nat.mul_le_mul_right _ num
  have pos : 0 < D := Fintype.card_pos
  have strict : fail.card < (univ : Finset (Fin (m+1) → ArrayOf m k J)).card := by
    rw [all]
    rw [pow_succ, mul_assoc] at rate
    have h := Nat.le_of_mul_le_mul_left rate (by positivity)
    have hD : 0 < D^(m+1) := by positivity
    omega
  obtain ⟨a, _, safe⟩ := exists_mem_not_mem_of_card_lt_card strict
  refine ⟨fun b j => mask (a b j), fun S small => ?_⟩
  by_contra h
  apply safe
  refine mem_biUnion.mpr ⟨S, mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), small⟩,
    Fintype.mem_piFinset.mpr ?_⟩
  intro b
  by_contra e
  exact h ⟨b, pass e⟩

/-- One choice of books works for every word and every start. Changing d
    changes the finite circuit, but does not require new dictionaries. -/
theorem allStarts (hm : 1 ≤ m) (hk : 1 ≤ k) {f : Word m → Prop}
    (C : Signed f) (mono : ∀ u v, u ⊆ v → f u → f v)
    (short : ∀ y, f y → ∃ S ⊆ y, S.card ≤ k ∧ f S) :
    ∃ books : Fin (m+1) → Book m (length m k),
    ∀ (x : Word m) (a d : ℕ),
      answer C x books a d ↔ a+d < x.card ∨ (a ≤ x.card ∧ f x) := by
  obtain ⟨books, good⟩ := simultaneous hm hk (le_refl (length m k))
  exact ⟨books, fun x a d => clip C x mono k short books good a d⟩

#print axioms allStarts
#print axioms risk
#print axioms half
#print axioms simultaneous

end Cover
