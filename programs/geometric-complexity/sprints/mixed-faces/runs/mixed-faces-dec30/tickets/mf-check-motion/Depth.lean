import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Independently sample a word pair and a flag at each label. On each axis,
    only a strict positive maximum of the flagged depths can win a charge.
    No independence between the two axes is needed. -/
namespace PrefixCheck
open Finset
variable {J K O : Type} [Fintype J] [DecidableEq J] [Fintype O] [Fintype K]

/-- Exchange one label with a fresh independent draw. -/
lemma resample (j : J) (f : (J → O) → ℝ) :
    (∑ x : J → O, ∑ y, f (Function.update x j y)) =
      Fintype.card O * ∑ x, f x := by
  let swap : (J → O) × O → (J → O) × O := fun z =>
    (Function.update z.1 j z.2, z.1 j)
  have inv : Function.Involutive swap := by
    rintro ⟨x, y⟩
    simp [swap, Function.update_idem]
  let e := Function.Involutive.toPerm swap inv
  have h := Fintype.sum_equiv e
    (fun z => f (Function.update z.1 j z.2)) (fun z => f z.1) (fun _ => rfl)
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at h
  simpa only [sum_const, card_univ, nsmul_eq_mul, ← mul_sum] using h

def bar (d : J → O → ℕ) (j : J) (x : J → O) : ℕ :=
  (univ.erase j).sup (fun i => d i (x i)) + 1

omit [Fintype O] in
lemma bar_update (d : J → O → ℕ) (j : J) (x : J → O) (y : O) :
    bar d j (Function.update x j y) = bar d j x := by
  unfold bar
  congr 1
  apply sup_congr rfl
  intro i hi
  rw [Function.update_of_ne (mem_erase.mp hi).1]

omit [Fintype O] in
lemma beats (d : J → O → ℕ) (x : J → O) {j i : J} (ne : i ≠ j)
    (win : bar d j x ≤ d j (x j)) : d i (x i) < d j (x j) := by
  exact lt_of_lt_of_le
    (Nat.lt_succ_of_le (le_sup (f := fun k => d k (x k)) (mem_erase.mpr ⟨ne, mem_univ i⟩)))
    win

abbrev Draw (K : Type) := K × Bool
def off (z : Draw K) : ℝ := if z.2 then 0 else 1

omit [Fintype K] in
/-- The all-false flag event is taken out explicitly. A tie at the
    largest depth results in zero winners, including the all-zero case. -/
lemma unique (d : J → Draw K → ℕ) (dead : ∀ j k, d j (k, false) = 0)
    (x : J → Draw K) :
    (∑ j, if bar d j x ≤ d j (x j) then (1 : ℝ) else 0) ≤
      1 - ∏ j, off (x j) := by
  by_cases h : ∃ j, bar d j x ≤ d j (x j)
  · obtain ⟨j, hj⟩ := h
    have flag : off (x j) = 0 := by
      have pos : 0 < d j (x j) := lt_of_lt_of_le (Nat.succ_pos _) hj
      have tr : (x j).2 = true := by
        cases hx : x j with
        | mk k b =>
          rw [hx] at pos
          cases b
          · simp [dead] at pos
          · rfl
      simp [off, tr]
    rw [prod_eq_zero (mem_univ j) flag, sub_zero, sum_eq_single_of_mem j (mem_univ _),
      if_pos hj]
    intro i _ hi
    exact if_neg fun hw => (beats d x hi hj).asymm (beats d x (Ne.symm hi) hw)
  · push_neg at h
    have bound : (∏ j, off (x j)) ≤ ∏ _j : J, (1 : ℝ) := by
      apply prod_le_prod
      · intro i _
        unfold off
        split <;> norm_num
      · intro i _
        unfold off
        split <;> norm_num
    simp only [prod_const_one] at bound
    simpa only [if_neg (not_le_of_gt (h _)), sum_const_zero] using sub_nonneg.mpr bound

lemma flag_mass :
    (∑ x : J → Draw K, ∏ j, off (x j)) = (Fintype.card K : ℝ)^Fintype.card J := by
  have single : ∑ z : Draw K, off z = (Fintype.card K : ℝ) := by
    rw [Fintype.sum_prod_type]
    simp [Fintype.sum_bool, off]
  rw [← Fintype.prod_sum (κ := fun _ : J => Draw K) (fun _ z => off z)]
  simp only [single, prod_const, card_univ]

variable [Nonempty K]

/-- f counts forced steps from the supplied cutoff and is zero if the
    label's flag is off. The local assumption comes from the suffix tree. -/
theorem side (d : J → Draw K → ℕ) (f : J → ℕ → Draw K → ℝ)
    (dead : ∀ j k, d j (k, false) = 0)
    (moment : ∀ j t, 0 < t → (∑ z, f j t z ^ 2) ≤
      9/8 * ∑ z, if t ≤ d j z then (1 : ℝ) else 0) :
    (∑ x : J → Draw K, ∑ j, f j (bar d j x) (x j) ^ 2) ≤
      9/8 * (Fintype.card (J → Draw K) - (Fintype.card K : ℝ)^Fintype.card J) := by
  have step (j : J) :
      (∑ x : J → Draw K, f j (bar d j x) (x j) ^ 2) ≤
        9/8 * ∑ x, if bar d j x ≤ d j (x j) then (1 : ℝ) else 0 := by
    have pos : (0 : ℝ) < Fintype.card (Draw K) := by exact_mod_cast Fintype.card_pos
    apply le_of_mul_le_mul_left _ pos
    rw [← resample j, mul_left_comm, ← resample j, mul_sum]
    refine sum_le_sum fun x _ => ?_
    simp only [bar_update, Function.update_self]
    exact moment j _ (Nat.succ_pos _)
  rw [sum_comm]
  apply (sum_le_sum fun j _ => step j).trans
  rw [← mul_sum, sum_comm]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  have h := sum_le_sum (s := univ) fun x _ => unique d dead x
  rwa [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one, flag_mass] at h

/-- Arbitrarily dependent axes on the same word pairs and flags. -/
theorem both (d e : J → Draw K → ℕ) (f g : J → ℕ → Draw K → ℝ)
    (dx : ∀ j k, d j (k, false) = 0) (dy : ∀ j k, e j (k, false) = 0)
    (mx : ∀ j t, 0 < t → (∑ z, f j t z ^ 2) ≤
      9/8 * ∑ z, if t ≤ d j z then (1 : ℝ) else 0)
    (my : ∀ j t, 0 < t → (∑ z, g j t z ^ 2) ≤
      9/8 * ∑ z, if t ≤ e j z then (1 : ℝ) else 0) :
    (∑ x : J → Draw K, ∑ j, f j (bar d j x) (x j) * g j (bar e j x) (x j)) ≤
      9/8 * (Fintype.card (J → Draw K) - (Fintype.card K : ℝ)^Fintype.card J) := by
  let u (x : J → Draw K) (j : J) := f j (bar d j x) (x j)
  let v (x : J → Draw K) (j : J) := g j (bar e j x) (x j)
  have cmp : 2 * (∑ x, ∑ j, u x j * v x j) ≤
      (∑ x, ∑ j, u x j ^ 2) + ∑ x, ∑ j, v x j ^ 2 := by
    rw [mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun x _ => ?_
    rw [mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun j _ => by nlinarith [sq_nonneg (u x j - v x j)]
  unfold u v at cmp
  linarith [side d f dx mx, side e g dy my]

#print axioms side
#print axioms both
end PrefixCheck
