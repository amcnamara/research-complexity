import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- Ordered exact repair over real subspaces.
   See the accompanying note for attribution to Duursma, Prakash and
   Krishnan, and Tian, and the application to common readings. -/
namespace RepairRank
open Finset Module

variable {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

noncomputable def dim (X : Submodule ℝ E) : ℝ := finrank ℝ X
noncomputable def inc (X Z : Submodule ℝ E) : ℝ := dim (X ⊔ Z) - dim Z

lemma monoD {X Y : Submodule ℝ E} (h : X ≤ Y) : dim X ≤ dim Y := by
  unfold dim
  exact_mod_cast Submodule.finrank_mono h

lemma inc_eq (X Z : Submodule ℝ E) : inc X Z = dim X - dim (X ⊓ Z) := by
  have eq : dim (X ⊔ Z) + dim (X ⊓ Z) = dim X + dim Z := by
    unfold dim
    exact_mod_cast Submodule.finrank_sup_add_finrank_inf_eq X Z
  unfold inc
  linarith

lemma inc_ge (X Z : Submodule ℝ E) : 0 ≤ inc X Z :=
  sub_nonneg.mpr (monoD le_sup_right)

lemma decrease {X Y Z : Submodule ℝ E} (h : Y ≤ Z) : inc X Z ≤ inc X Y := by
  rw [inc_eq, inc_eq X Y]
  exact sub_le_sub_left (monoD (inf_le_inf_left X h)) _

omit [FiniteDimensional ℝ E] in
lemma swap (X S C : Submodule ℝ E) :
    inc X C - inc X (C ⊔ S) = inc S C - inc S (C ⊔ X) := by
  unfold inc
  simp only [sup_comm, sup_left_comm, sup_assoc]
  ring

/-- Charge one incoming message. The new conditioning space Y includes
the part of the sender already visible to its predecessors. -/
theorem charge {X S C T Z Y W : Submodule ℝ E}
    (zc : Z ≤ C) (ct : C ⊔ X ≤ T) (sw : S ≤ W) (keep : W ⊓ T ≤ Y) :
    inc X C + inc S Y ≤ inc X (C ⊔ S) + inc S Z := by
  have h : S ⊓ (C ⊔ X) ≤ S ⊓ Y :=
    le_inf inf_le_left ((inf_le_inf sw ct).trans keep)
  have h' : inc S Y ≤ inc S (C ⊔ X) := by
    rw [inc_eq, inc_eq S (C ⊔ X)]
    exact sub_le_sub_left (monoD h) _
  linarith only [swap X S C, decrease (X := S) zc, h']

def pref (W : ℕ → Submodule ℝ E) : ℕ → Submodule ℝ E
  | 0 => ⊥
  | i+1 => pref W i ⊔ W i

section
omit [FiniteDimensional ℝ E]
lemma pref_mono (W : ℕ → Submodule ℝ E) : Monotone (pref W) :=
  monotone_nat_of_le_succ fun i => by rw [pref]; exact le_sup_left

lemma mem_pref {n i : ℕ} (W : ℕ → Submodule ℝ E) (h : i < n) : W i ≤ pref W n :=
  le_trans (show W i ≤ pref W (i+1) by rw [pref]; exact le_sup_right)
    (pref_mono W h)

lemma pref_le {n : ℕ} {W : ℕ → Submodule ℝ E} {X : Submodule ℝ E}
    (h : ∀ i < n, W i ≤ X) : pref W n ≤ X := by
  induction n with
  | zero => exact bot_le
  | succ n ih =>
    rw [pref]
    exact sup_le (ih fun i hi => h i (Nat.lt_succ_of_lt hi)) (h n (Nat.lt_succ_self n))

end
omit [FiniteDimensional ℝ E] in
lemma chain (W : ℕ → Submodule ℝ E) (Z : Submodule ℝ E) (n : ℕ) :
    (∑ i ∈ range n, inc (W i) (pref W i ⊔ Z)) = inc (pref W n) Z := by
  induction n with
  | zero => simp [pref, inc]
  | succ n ih =>
    rw [sum_range_succ, ih, pref]
    unfold inc
    rw [sup_left_comm (W n), ← sup_assoc (pref W n) (W n) Z]
    ring

variable (W : ℕ → Submodule ℝ E) (S : ℕ → ℕ → Submodule ℝ E) (n : ℕ)

def part (W : ℕ → Submodule ℝ E) (Z : Submodule ℝ E) (i : ℕ) : Submodule ℝ E := W i ⊓ (pref W i ⊔ Z)
def nextSpace (W : ℕ → Submodule ℝ E) (n : ℕ) (Z : Submodule ℝ E) : Submodule ℝ E := pref (part W Z) n ⊔ Z
noncomputable def mass (W : ℕ → Submodule ℝ E) (n : ℕ) (Z : Submodule ℝ E) := inc (pref W n) Z
noncomputable def nodes (W : ℕ → Submodule ℝ E) (n : ℕ) (Z : Submodule ℝ E) := ∑ i ∈ range n, inc (W i) Z
noncomputable def traffic (S : ℕ → ℕ → Submodule ℝ E) (n : ℕ) (Z : Submodule ℝ E) := ∑ j ∈ range n, ∑ i ∈ range n, inc (S i j) Z

omit [FiniteDimensional ℝ E] in
lemma keep (Z : Submodule ℝ E) (i : ℕ) (hi : i < n) :
    W i ⊓ (pref W i ⊔ Z) ≤ nextSpace W n Z :=
  (mem_pref (part W Z) hi).trans le_sup_left

lemma next_nodes (Z : Submodule ℝ E) :
    nodes W n (nextSpace W n Z) ≤ mass W n Z := by
  unfold nodes mass
  rw [← chain]
  apply sum_le_sum
  intro i hi
  rw [inc_eq, inc_eq (W i) (pref W i ⊔ Z)]
  exact sub_le_sub_left (monoD (le_inf inf_le_left
    (keep W n Z i (mem_range.mp hi)))) _

lemma next_mass (Z : Submodule ℝ E) :
    2 * mass W n Z - nodes W n Z ≤ mass W n (nextSpace W n Z) := by
  have step : inc (pref (part W Z) n) Z ≤ nodes W n Z - mass W n Z := by
    unfold nodes mass
    rw [← chain, ← chain W, ← sum_sub_distrib]
    refine sum_le_sum fun i _ => ?_
    refine le_trans (decrease (X := part W Z i) le_sup_right) ?_
    rw [inc_eq, inc_eq (W i) Z, inc_eq (W i) (pref W i ⊔ Z)]
    unfold part
    rw [inf_assoc, inf_eq_right.mpr (show Z ≤ pref W i ⊔ Z from le_sup_right)]
    linarith
  have larger := monoD (sup_le_sup_left (show Z ≤ nextSpace W n Z from le_sup_right) (pref W n))
  simp only [mass, nextSpace, inc] at step larger ⊢
  linarith

lemma receiver (Z : Submodule ℝ E) (j : ℕ)
    (sub : ∀ i < n, S i j ≤ W i) (zero : ∀ i < n, i ≤ j → S i j = ⊥)
    (repair : W j ≤ pref W j ⊔ pref (fun i => S i j) n) :
    inc (W j) (pref W j ⊔ Z) + (∑ i ∈ range n, inc (S i j) (nextSpace W n Z)) ≤
      ∑ i ∈ range n, inc (S i j) Z := by
  let C := fun i => pref (fun a => S a j) i ⊔ (pref W j ⊔ Z)
  have step (i : ℕ) (hi : i < n) :
      inc (W j) (C i) + inc (S i j) (nextSpace W n Z) ≤
        inc (W j) (C (i+1)) + inc (S i j) Z := by
    by_cases hij : i ≤ j
    · simp [C, pref, zero i hi hij, inc]
    have h : j < i := Nat.lt_of_not_ge hij
    have c : C i ⊔ W j ≤ pref W i ⊔ Z := by
      have p : pref (fun a => S a j) i ≤ pref W i :=
        pref_le fun a ha => (sub a (ha.trans hi)).trans (mem_pref W ha)
      exact sup_le (sup_le (p.trans le_sup_left)
        (sup_le_sup_right (pref_mono W h.le) _)) ((mem_pref W h).trans le_sup_left)
    have eq : C (i+1) = C i ⊔ S i j := by
      unfold C
      rw [pref]
      ac_rfl
    rw [eq]
    exact charge (le_sup_right.trans le_sup_right) c (sub i hi) (keep W n Z i hi)
  have endC : W j ≤ C n := repair.trans (sup_le (le_sup_left.trans le_sup_right) le_sup_left)
  have sum := sum_le_sum (s := range n) fun i h => step i (mem_range.mp h)
  rw [sum_add_distrib, sum_add_distrib] at sum
  have tel := Finset.sum_range_sub (fun i => inc (W j) (C i)) n
  rw [sum_sub_distrib] at tel
  have first : C 0 = pref W j ⊔ Z := by simp [C, pref]
  have last : inc (W j) (C n) = 0 := by simp [inc, sup_eq_right.mpr endC]
  rw [first, last] at tel
  linarith only [tel, sum]

/-- Ordered bound, with messages only from later senders. No symmetry premise. -/
theorem ordered (sub : ∀ j < n, ∀ i < n, S i j ≤ W i)
    (zero : ∀ j < n, ∀ i < n, i ≤ j → S i j = ⊥)
    (repair : ∀ j < n, W j ≤ pref W j ⊔ pref (fun i => S i j) n)
    (r : ℕ) (Z : Submodule ℝ E) :
    ((r:ℝ)+1) * (r+2) * mass W n Z ≤
      (r:ℝ) * (r+1) * nodes W n Z + 2 * traffic S n Z := by
  have tr (D : Submodule ℝ E) :
      mass W n D + traffic S n (nextSpace W n D) ≤ traffic S n D := by
    unfold mass traffic
    rw [← chain, ← sum_add_distrib]
    exact sum_le_sum fun j hj =>
      receiver W S n D j (sub j (mem_range.mp hj)) (zero j (mem_range.mp hj))
        (repair j (mem_range.mp hj))
  induction r generalizing Z with
  | zero =>
    have pos : 0 ≤ traffic S n (nextSpace W n Z) :=
      sum_nonneg fun _ _ => sum_nonneg fun _ _ => inc_ge _ _
    push_cast
    linarith only [tr Z, pos]
  | succ r ih =>
    have h := ih (nextSpace W n Z)
    have p : (0 : ℝ) ≤ (r:ℝ) := Nat.cast_nonneg r
    have m := mul_le_mul_of_nonneg_left (next_mass W n Z)
      (show 0 ≤ ((r:ℝ)+1)*(r+2) by positivity)
    have a := mul_le_mul_of_nonneg_left (next_nodes W n Z)
      (show 0 ≤ (r:ℝ)*(r+1) by positivity)
    push_cast
    linarith only [h, tr Z, m, a]

#print axioms charge
#print axioms chain
#print axioms receiver
#print axioms next_nodes
#print axioms next_mass
#print axioms ordered
end RepairRank
