import Rolling
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Count coin strings directly. Only the random points at the edges
are independent. Consecutive tests read a common block.
-/
namespace RepeatDonor
open Polynomial Finset
open scoped Classical
noncomputable section

variable {F I : Type} [Field F] [Fintype F] [Fintype I] {R N : ℕ}

def hit (p q : F[X]) := univ.filter fun z => p.eval z = q.eval z

theorem few {p q : F[X]} (l : p.degree < R) (r : q.degree < R) (ne : p ≠ q) :
    (hit p q).card < R := by
  have nz := sub_ne_zero.mpr ne
  have d : (p-q).natDegree < R := (natDegree_lt_iff_degree_lt nz).mpr
    ((degree_sub_le p q).trans_lt (max_lt l r))
  apply lt_of_le_of_lt _ d
  apply card_le_degree_of_subset_roots
  intro b hb
  have e : p.eval b = q.eval b := (mem_filter.mp (show b ∈ hit p q from hb)).2
  rw [mem_roots nz]
  exact show (p-q).eval b = 0 by rw [eval_sub,e,sub_self]

def faults (p q : I → F[X]) := univ.filter fun i => p i ≠ q i

def pass (p q : I → F[X]) (b : I → F) :=
  ∀ i, (p i).eval (b i) = (q i).eval (b i)

theorem joint (p q : I → F[X]) (l : ∀ i, (p i).degree < R) (r : ∀ i, (q i).degree < R)
    (small : R ≤ N) (ext : Fintype.card F = N*N) :
    #{b | pass p q b} * N^(faults p q).card ≤ Fintype.card (I → F) := by
  let H (i : I) := hit (p i) (q i)
  have eq : univ.filter (pass p q) = Fintype.piFinset H := by
    ext b
    simp [Fintype.mem_piFinset, H, hit, pass]
  have one (i : I) : (H i).card * (if i ∈ faults p q then N else 1) ≤ Fintype.card F := by
    split
    · rename_i h
      rw [ext]
      exact Nat.mul_le_mul_right N ((few (l i) (r i) (mem_filter.mp h).2).le.trans small)
    · rw [mul_one]
      exact card_le_univ _
  have h : (∏ i, (H i).card * (if i ∈ faults p q then N else 1)) ≤
      ∏ _i : I, Fintype.card F :=
    Finset.prod_le_prod' (fun i _ => one i)
  rw [prod_mul_distrib,prod_ite_mem,univ_inter,prod_const] at h
  rw [eq,Fintype.card_piFinset,Fintype.card_pi]
  exact h

theorem tapeBound (S U : I → Finset F) (V : Finset F) (x y : I → F → F)
    (hs : ∀ i, coset (S i) V) (hu : ∀ i, coset (U i) V)
    (cs : ∀ i, (S i).card = R) (cu : ∀ i, (U i).card = R)
    (small : R ≤ N) (ext : Fintype.card F = N*N) :
    #{b : I → F | ∀ i, runSum (S i) (x i) (b i) = runSum (U i) (y i) (b i)} *
    N^(faults (fun i => poly (S i) (x i)) (fun i => poly (U i) (y i))).card ≤
      Fintype.card (I → F) := by
  let p i := poly (S i) (x i)
  let q i := poly (U i) (y i)
  have eq : (fun b : I → F => ∀ i, runSum (S i) (x i) (b i) = runSum (U i) (y i) (b i))
      = pass p q := by
    funext b
    exact propext (forall_congr' fun i => compare (hs i) (hu i) _ _ _)
  have l (i : I) : (p i).degree < R := by
    rw [← cs i]
    exact Lagrange.degree_interpolate_lt _ Function.injective_id.injOn
  have r (i : I) : (q i).degree < R := by
    rw [← cu i]
    exact Lagrange.degree_interpolate_lt _ Function.injective_id.injOn
  simp only [eq]
  exact joint p q l r small ext

end
end RepeatDonor

#print axioms RepeatDonor.few
#print axioms RepeatDonor.joint
#print axioms RepeatDonor.tapeBound
