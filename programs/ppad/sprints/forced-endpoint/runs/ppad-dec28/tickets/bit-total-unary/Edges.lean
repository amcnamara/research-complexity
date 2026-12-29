import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlockEdges
open Finset Function
abbrev K := ZMod 2
abbrev Word (d : ℕ) := Fin d → Bool
abbrev Edge (d : ℕ) := Fin d × Word d
abbrev Cube (d : ℕ) := Fin d → Bool → K

variable {r d t : ℕ}
def block (u : Cube d) (x : Word d) := ∏ i, u i (x i)
def edge (e : Edge d) (b : Bool) : Word d := update e.2 e.1 b
def diff (f : Word d → K) (e : Edge d) := ∑ b, f (edge e b)
def parity (x : Word d) : K := ∑ i, if x i then 1 else 0

lemma xor_self : ∀ u : K, u + u = 0 := by decide
lemma xor_pair : ∀ a b : K, a ≠ b → a + b = 1 := by decide
lemma value : ∀ a b : K, (a*b).val = a.val*b.val := by decide
lemma one_val : (1 : K).val = 1 := by decide

lemma val_prod {A : Type} (s : Finset A) (v : A → K) :
    (∏ i ∈ s, v i).val = ∏ i ∈ s, (v i).val := by
  classical
  induction s using Finset.induction_on with
  | empty => rw [prod_empty, prod_empty, one_val]
  | @insert i s hi ih => rw [prod_insert hi, prod_insert hi, value, ih]

lemma diff_parity (e : Edge d) : diff parity e = 1 := by
  have val (b : Bool) : parity (edge e b) =
      (if b then (1:K) else 0) + ∑ j ∈ univ.erase e.1, if e.2 j then (1:K) else 0 := by
    unfold parity edge
    rw [← add_sum_erase _ _ (mem_univ e.1), update_self]
    congr 1
    refine sum_congr rfl fun j hj => ?_
    rw [update_of_ne (mem_erase.mp hj).1]
  rw [diff, Fintype.sum_bool, val, val]
  simp only [Bool.false_eq_true, ↓reduceIte, zero_add, add_assoc, xor_self, add_zero]

lemma change (u : Cube d) (i : Fin d) (x : Word d) :
    diff (block u) (i,x) =
      (u i true + u i false) * ∏ j, if j = i then 1 else u j (x j) := by
  have val (b : Bool) : block u (edge (i,x) b) =
      u i b * ∏ j, if j = i then 1 else u j (x j) := by
    change block u (update x i b) = _
    unfold block
    rw [← mul_prod_erase _ _ (mem_univ i), update_self]
    congr 1
    conv_rhs => rw [← mul_prod_erase _ _ (mem_univ i), if_pos rfl, one_mul]
    refine prod_congr rfl fun j hj => ?_
    have ne := (mem_erase.mp hj).1
    rw [update_of_ne ne, if_neg ne]
  rw [diff, Fintype.sum_bool, val, val, add_mul]

def active (u : Cube d) := univ.filter (fun j => u j true ≠ u j false)

lemma single (u : Cube d) (i : Fin d) :
    (∑ x : Word d, (diff (block u) (i,x)).val) * 2^(active u).card ≤ 2*2^d := by
  by_cases h : u i true = u i false
  · simp [change, h, xor_self]
  let g (j : Fin d) (b : Bool) : K := if j = i then 1 else u j b
  have eq (x : Word d) : (diff (block u) (i,x)).val = ∏ j, (g j (x j)).val := by
    rw [change, xor_pair _ _ h, one_mul, val_prod]
  have act : 2^(active u).card =
      ∏ j, if u j true ≠ u j false then (2:ℕ) else 1 := by
    rw [← prod_filter, prod_const]
    rfl
  simp_rw [eq]
  rw [← Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun j b => (g j b).val),
    act, ← prod_mul_distrib]
  have target : 2*2^d = ∏ j : Fin d, (if j = i then 2 else 1) * (2:ℕ) := by
    rw [prod_mul_distrib, prod_ite_one, prod_const]
    · simp
    · intro x _ y _ hx hy; exact hx.trans hy.symm
  rw [target]
  refine prod_le_prod (fun _ _ => Nat.zero_le _) ?_
  intro j _
  rw [Fintype.sum_bool]
  by_cases ji : j = i
  · subst j
    simp [g, one_val, h]
  · simp only [g, if_neg ji]
    exact (show ∀ a b : K, (a.val + b.val) * (if a ≠ b then 2 else 1) ≤ 1 * 2
      by decide) _ _

lemma two_mul (k : ℕ) : 2*k ≤ 2^k := by
  induction k with
  | zero => decide
  | succ k ih =>
    cases k with
    | zero => decide
    | succ k =>
      rw [pow_succ]
      omega

/-- At most 2^d oriented edges of a d-cube cross any literal product. -/
theorem crossings (u : Cube d) :
    (∑ e : Edge d, (diff (block u) e).val) ≤ 2^d := by
  rw [Fintype.sum_prod_type, ← sum_subset (subset_univ (active u)) ?_]
  · apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^(active u).card by exact Nat.pow_pos (by decide))
    rw [sum_mul]
    calc
      _ ≤ ∑ _i ∈ active u, 2*2^d := sum_le_sum fun i _ => single u i
      _ = 2^d * (2*(active u).card) := by rw [sum_const, smul_eq_mul]; ring
      _ ≤ _ := Nat.mul_le_mul_left _ (two_mul _)
  · intro i _ hi
    have h : u i true = u i false := by simpa [active] using hi
    simp [change,h,xor_self]

abbrev Sample (r d : ℕ) := Fin r → Edge d
abbrev Data (r d : ℕ) := Fin r → Word d

def test (p : Sample r d) (x : Word r) : Data r d := fun j => edge (p j) (x j)
def answer (x : Data r d) : K := ∏ i, parity (x i)
def term (v : Fin r → Cube d) (x : Data r d) : K := ∏ i, block (v i) (x i)
def hit (v : Fin r → Cube d) (p : Sample r d) := ∏ i, diff (block (v i)) (p i)

lemma one_hit (p : Sample r d) : ∑ x : Word r, answer (test p x) = 1 := by
  unfold answer test
  rw [← Fintype.prod_sum (κ := fun _ : Fin r => Bool)
    (fun i b => parity (edge (p i) b))]
  exact prod_eq_one fun _ _ => diff_parity _

lemma kill_constant (hr : 0 < r) (c : K) : (∑ _ : Word r, c) = 0 := by
  obtain ⟨n,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hr.ne'
  rw [sum_const, card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin,
    pow_succ, mul_smul, two_smul, xor_self, smul_zero]

lemma term_hit (v : Fin r → Cube d) (p : Sample r d) :
    (∑ x : Word r, term v (test p x)) = hit v p := by
  unfold term test hit diff
  rw [Fintype.prod_sum (κ := fun _ : Fin r => Bool)]

lemma hit_bound (v : Fin r → Cube d) :
    (∑ p : Sample r d, (hit v p).val) ≤ (2^d)^r := by
  simp only [hit, val_prod]
  rw [← Fintype.prod_sum (κ := fun _ : Fin r => Edge d)
    (fun i e => (diff (block (v i)) e).val)]
  calc
    _ ≤ ∏ _i : Fin r, 2^d :=
      prod_le_prod (fun _ _ => Nat.zero_le _) (fun i _ => crossings (v i))
    _ = _ := by simp

/-- The lower bound permits repeated products, arbitrary one-bit masks
    in each product and one uncharged offset. -/
theorem lower (hr : 0 < r) (v : Fin t → Fin r → Cube d) (c : K)
    (exactly : ∀ x, answer x = c + ∑ j, term (v j) x) : d^r ≤ t := by
  have forced (p : Sample r d) : 1 ≤ ∑ j, (hit (v j) p).val := by
    have hh := one_hit p
    simp only [exactly, sum_add_distrib, kill_constant hr, zero_add] at hh
    rw [sum_comm] at hh
    simp only [term_hit] at hh
    by_contra! no
    have z : ∀ j, hit (v j) p = 0 := by
      intro j
      have small := lt_of_le_of_lt (single_le_sum
        (f := fun i => (hit (v i) p).val) (fun _ _ => Nat.zero_le _) (mem_univ j)) no
      exact (show ∀ a : K, a.val < 1 → a = 0 by decide) _ small
    simp [z] at hh
  apply Nat.le_of_mul_le_mul_right _ (show 0 < (2^d)^r from Nat.pow_pos (Nat.pow_pos (by decide)))
  calc
    _ = ∑ _p : Sample r d, 1 := by
      simp [Sample, Edge, Word, Fintype.card_fun, mul_pow]
    _ ≤ ∑ p : Sample r d, ∑ j, (hit (v j) p).val := sum_le_sum fun p _ => forced p
    _ = ∑ j, ∑ p : Sample r d, (hit (v j) p).val := sum_comm
    _ ≤ ∑ _j : Fin t, (2^d)^r := sum_le_sum fun j _ => hit_bound (v j)
    _ = _ := by simp

#print axioms crossings
#print axioms lower

end BlockEdges
