import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-!
A vector list is determined by its start and the grouped differences.
A node with a remaining bits uses a list of length 2^a. No polynomial
description or access to a circuit is used in the count.
-/
namespace DegreeRows
open Finset
open scoped Classical
noncomputable section

def dim (d k : ℕ) := ∑ i ∈ range (k+1), d.choose i

theorem pascal (d k : ℕ) : dim (d+1) (k+1) = dim d (k+1) + dim d k := by
  unfold dim
  rw [sum_range_succ' _ (k+1),sum_range_succ' (Nat.choose d) (k+1)]
  simp only [Nat.choose_succ_succ, Nat.choose_zero_right, sum_add_distrib, Nat.succ_eq_add_one]
  omega

theorem countNodes (d k : ℕ) : dim d (k+1) = 1 + ∑ i ∈ range d, dim i k := by
  induction d with
  | zero =>
    simp [dim,sum_range_succ',Nat.choose_zero_right]
  | succ d ih =>
    rw [pascal,ih,sum_range_succ,add_assoc]

variable {d : ℕ}
abbrev Rows (V : Type) (d : ℕ) := Fin (2^d) → V
def first (d : ℕ) : Fin (2^d) := ⟨0,by positivity⟩

-- The lower d-a-1 bits vanish at this index. The next one is set.
def edge (a : Fin d) (i : Fin (2^a.val)) : Fin (2^d) :=
  ⟨2^(d-a.val-1)*(2*i.val+1),by
    have ha := a.isLt
    have up : 2*i.val+1 < 2^(a.val+1) := by rw [pow_succ]; omega
    have h := Nat.mul_lt_mul_of_pos_left up (show 0 < 2^(d-a.val-1) by positivity)
    rwa [← pow_add,show d-a.val-1+(a.val+1) = d by omega] at h⟩

theorem edgeCover (j : Fin (2^d)) (nz : j.val ≠ 0) :
    ∃ a : Fin d, ∃ i, edge a i = j := by
  obtain ⟨h,_,⟨i,rfl⟩,eq⟩ := Nat.exists_eq_two_pow_mul_odd nz
  have lt : 2^h < (2:ℕ)^d :=
    lt_of_le_of_lt ((Nat.le_mul_of_pos_right (2^h) (show 0 < 2*i+1 by omega)).trans eq.ge)
      j.isLt
  have hd : h < d := lt_of_not_ge fun he => not_le_of_gt lt (Nat.pow_le_pow_right (by decide) he)
  let a : Fin d := ⟨d-h-1,by omega⟩
  have ha : a.val = d-h-1 := rfl
  have up : 2*i+1 < 2^(a.val+1) := by
    apply (Nat.mul_lt_mul_left (by positivity : 0 < 2^h)).mp
    rw [← eq,← pow_add,show h+(a.val+1) = d by omega]
    exact j.isLt
  rw [pow_succ] at up
  refine ⟨a,⟨i,by omega⟩,Fin.ext ?_⟩
  change 2^(d-a.val-1)*(2*i+1) = j.val
  rw [show d-a.val-1 = h by omega,← eq]

def prior (j : Fin (2^d)) : Fin (2^d) := ⟨j.val-1,by omega⟩

variable {V : Type} [AddCommGroup V]

def child (x : Rows V d) (a : Fin d) : Rows V a.val :=
  fun i => x (edge a i) - x (prior (edge a i))

theorem determined {x y : Rows V d} (init : x (first d) = y (first d))
    (sub : ∀ a, child x a = child y a) : x = y := by
  have point (j : ℕ) (hj : j < 2^d) : x ⟨j,hj⟩ = y ⟨j,hj⟩ := by
    induction j with
    | zero => exact init
    | succ j ih =>
      obtain ⟨a,i,eq⟩ := edgeCover (d := d) ⟨j+1,hj⟩ (by simp)
      have step := congrFun (sub a) i
      simp only [child,eq,prior,Nat.add_sub_cancel,ih (by omega),sub_left_inj] at step
      exact step
  exact funext fun j => point _ j.isLt

def consistent : (k d : ℕ) → Rows V d → Prop
  | 0,d,x => ∀ j, x j = x (first d)
  | k+1,_,x => ∀ a, consistent k a.val (child x a)

abbrev Valid (V : Type) [AddCommGroup V] (d k : ℕ) := {x : Rows V d // consistent k d x}

theorem recordCount [Fintype V] (k d : ℕ) :
    Fintype.card (Valid V d k) ≤ (Fintype.card V) ^ dim d k := by
  induction k generalizing d with
  | zero =>
    have inj : Function.Injective (fun x : Valid V d 0 => x.val (first d)) := by
      intro x y eq
      apply Subtype.ext
      funext j
      exact (x.property j).trans (eq.trans (y.property j).symm)
    simpa [dim] using Fintype.card_le_of_injective _ inj
  | succ k ih =>
    let split (x : Valid V d (k+1)) : V × ((a : Fin d) → Valid V a.val k) :=
      (x.val (first d),fun a => ⟨child x.val a,x.property a⟩)
    have inj : Function.Injective split := by
      intro x y h
      exact Subtype.ext (determined (congrArg Prod.fst h)
        (fun a => congrArg Subtype.val (congrFun (congrArg Prod.snd h) a)))
    apply le_trans (Fintype.card_le_of_injective _ inj)
    rw [Fintype.card_prod,Fintype.card_pi,countNodes,pow_add,pow_one,
      ← Fin.sum_univ_eq_sum_range (fun i => dim i k),← prod_pow_eq_pow_sum]
    exact Nat.mul_le_mul_left _ (prod_le_prod (fun _ _ => Nat.zero_le _) (fun a _ => ih a.val))

end
end DegreeRows
#print axioms DegreeRows.pascal
#print axioms DegreeRows.countNodes
#print axioms DegreeRows.edgeCover
#print axioms DegreeRows.determined
#print axioms DegreeRows.recordCount
